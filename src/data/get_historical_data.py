import json
import os
import time
from datetime import date

import requests

from src.config import JOLPICA_BASE_URL, RAW_DATA_DIR


class IngestionError(Exception):
    """Collecte incomplète ou invalide : rien ne doit être écrit sur disque."""


def fetch_page(endpoint, limit=100, offset=0, retries=5):
    """
    Effectue une requête HTTP GET avec gestion robuste des erreurs et du Rate Limiting.
    """
    url = f"{JOLPICA_BASE_URL}/{endpoint}.json?limit={limit}&offset={offset}"

    for attempt in range(retries):
        try:
            # Délai entre deux requêtes (limite de débit de l'API)
            time.sleep(0.8)

            response = requests.get(url, timeout=20)

            if response.status_code == 429:
                wait_time = (attempt + 1) * 10
                print(f"[429] Limite de débit atteinte, reprise dans {wait_time} s")
                time.sleep(wait_time)
                continue

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            wait = (attempt + 1) * 2
            print(f"Tentative {attempt + 1}/{retries} échouée ({e}), reprise dans {wait} s")
            time.sleep(wait)

    raise IngestionError(f"Échec définitif après {retries} tentatives : {url}")


# Clé de la liste d'éléments comptés par l'API dans chaque bloc (course ou classement)
NESTED_KEYS = {
    "results": "Results",
    "driverstandings": "DriverStandings",
    "constructorstandings": "ConstructorStandings",
    "qualifying": "QualifyingResults",
    "sprint": "SprintResults",
}


def count_items(items, resource_type):
    """
    Compte les éléments comme l'API compte son champ 'total'.
    Pour results et standings, 'total' compte les lignes imbriquées
    (résultats, positions au classement), pas les courses.
    """
    nested_key = NESTED_KEYS.get(resource_type)
    if nested_key is None:
        return len(items)
    return sum(len(block.get(nested_key, [])) for block in items)


def merge_split_blocks(items, resource_type):
    """
    La pagination de l'API découpe par ligne imbriquée : une même course peut
    donc arriver en deux morceaux sur deux pages. On regroupe par (season, round).
    """
    nested_key = NESTED_KEYS.get(resource_type)
    if nested_key is None:
        return items
    merged = {}
    for block in items:
        key = (block.get("season"), block.get("round"))
        if key in merged:
            merged[key][nested_key].extend(block.get(nested_key, []))
        else:
            merged[key] = {**block, nested_key: list(block.get(nested_key, []))}
    return list(merged.values())


def get_all(endpoint):
    """
    Récupère l'intégralité des données d'un endpoint via pagination.
    Lève IngestionError si une page échoue ou si le nombre d'éléments
    collectés ne correspond pas au total annoncé par l'API.
    """
    all_results = []
    limit = 100
    offset = 0

    # Clés Table/List des réponses Ergast/Jolpica
    mapping = {
        "drivers": ("DriverTable", "Drivers"),
        "circuits": ("CircuitTable", "Circuits"),
        "constructors": ("ConstructorTable", "Constructors"),
        "results": ("RaceTable", "Races"),
        "qualifying": ("RaceTable", "Races"),
        "sprint": ("RaceTable", "Races"),
        "seasons": ("SeasonTable", "Seasons"),
        "driverstandings": ("StandingsTable", "StandingsLists"),
        "constructorstandings": ("StandingsTable", "StandingsLists")
    }

    # Type de ressource : 'results' pour l'endpoint '2026/results'
    resource_type = endpoint.split('/')[-1]
    table_key, list_key = mapping.get(resource_type, (f"{resource_type.capitalize()}Table", resource_type.capitalize()))

    total = None
    while True:
        data = fetch_page(endpoint, limit, offset)
        try:
            mr_data = data['MRData']
            new_items = mr_data[table_key][list_key]
            page_total = int(mr_data['total'])
        except (KeyError, TypeError, ValueError) as e:
            raise IngestionError(f"Réponse inattendue pour {endpoint} (offset {offset}) : {e}")

        # Le total ne doit pas changer pendant la pagination
        if total is None:
            total = page_total
        elif page_total != total:
            raise IngestionError(f"{endpoint} : total modifié en cours de collecte ({total} -> {page_total})")

        all_results.extend(new_items)
        current_count = count_items(all_results, resource_type)
        print(f"{endpoint} : {current_count} / {total}")

        # La pagination porte sur les mêmes lignes que 'total'
        if current_count >= total or not new_items:
            break
        offset += limit

    # Contrôle du nombre de lignes avant toute écriture
    if current_count != total:
        raise IngestionError(f"{endpoint} : {current_count} éléments collectés pour {total} attendus")

    return merge_split_blocks(all_results, resource_type)


def save_raw_json(data, resource_path):
    """
    Enregistre une réponse en JSON dans RAW_DATA_DIR, sous-dossiers compris (results/results_1950.json).
    """
    file_path = RAW_DATA_DIR / f"{resource_path}.json"

    file_path.parent.mkdir(parents=True, exist_ok=True)

    # Écriture atomique : fichier temporaire puis renommage.
    # Un arrêt en cours d'écriture ne laisse jamais de JSON tronqué.
    tmp_path = file_path.with_name(file_path.name + ".tmp")
    with open(tmp_path, "w", encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    os.replace(tmp_path, file_path)

    print(f"Sauvegarde : {file_path}")
    return file_path


# Premières saisons couvertes par l'API pour ces ressources
FIRST_CONSTRUCTOR_STANDINGS = 1958
FIRST_QUALIFYING = 1994
FIRST_SPRINT = 2021


def season_targets(year):
    """Fichiers bruts attendus pour une saison : chemin (sans .json) -> endpoint Jolpica."""
    y = int(year)
    targets = {
        f"results/results_{year}": f"{year}/results",
        f"standings/drivers_{year}": f"{year}/driverstandings",
    }
    if y >= FIRST_CONSTRUCTOR_STANDINGS:
        targets[f"standings/constructors_{year}"] = f"{year}/constructorstandings"
    if y >= FIRST_QUALIFYING:
        targets[f"qualifying/qualifying_{year}"] = f"{year}/qualifying"
    if y >= FIRST_SPRINT:
        targets[f"sprint/sprint_{year}"] = f"{year}/sprint"
    return targets


def run_main_ingestion(refresh_years=None):
    """
    Collecte tout l'historique, saison par saison.

    refresh_years : saisons à retélécharger même si elles sont déjà archivées.
    Par défaut, la dernière saison connue de l'API et l'année civile en cours,
    pour ne pas figer une saison inachevée.
    """
    # 1. Référentiels globaux
    print("Référentiels")
    # 'seasons' est toujours rafraîchi : c'est lui qui fait apparaître une nouvelle saison
    always_refresh = {"seasons"}
    global_targets = ["drivers", "constructors", "circuits", "seasons"]
    for target in global_targets:
        if target in always_refresh or not (RAW_DATA_DIR / f"{target}.json").exists():
            data = get_all(target)
            save_raw_json(data, target)
        else:
            print(f"{target} : déjà archivé")

    # 2. Ressources saison par saison
    print("\nRésultats et classements, saison par saison")

    with open(RAW_DATA_DIR / "seasons.json", "r") as f:
        seasons = json.load(f)
        years = [s['season'] for s in seasons]

    if refresh_years is None:
        refresh_years = {max(years, key=int), str(date.today().year)}
    refresh_years = {str(y) for y in refresh_years}

    failed = []
    for year in sorted(years, reverse=True):
        targets = season_targets(year)
        missing = {path: ep for path, ep in targets.items() if not (RAW_DATA_DIR / f"{path}.json").exists()}
        if not missing and year not in refresh_years:
            print(f"Saison {year} : déjà archivée")
            continue
        todo = targets if year in refresh_years else missing

        print(f"\nSaison {year}{' (mise à jour)' if year in refresh_years else ''} : {', '.join(todo)}")
        try:
            # Saison collectée en entier avant toute écriture
            collected = {path: get_all(endpoint) for path, endpoint in todo.items()}
        except IngestionError as e:
            print(f"[ÉCHEC] Saison {year} : {e}. Aucun fichier écrit.")
            failed.append(year)
            continue
        for path, data in collected.items():
            save_raw_json(data, path)

        # Pause entre deux saisons (limite de débit)
        time.sleep(2)

    if failed:
        raise IngestionError(f"Saisons non collectées : {', '.join(failed)}. Relancer l'ingestion.")

if __name__ == "__main__":
    run_main_ingestion()
