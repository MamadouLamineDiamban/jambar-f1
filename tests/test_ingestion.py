"""Collecte : une réponse incomplète ou incohérente n'est jamais écrite sur disque. Aucun accès réseau."""
import json

import pytest

from src.data import get_historical_data as g


def page(races, total):
    return {"MRData": {"total": str(total), "RaceTable": {"Races": races}}}


def race(round_, *drivers):
    return {"season": "2023", "round": str(round_), "Results": [{"driverId": d} for d in drivers]}


@pytest.fixture
def pages(monkeypatch):
    """Sert des pages préparées à la place de l'API et garde la trace des décalages demandés."""
    served, offsets = [], []

    def fake_fetch(endpoint, limit=100, offset=0, retries=5):
        offsets.append(offset)
        return served.pop(0)

    monkeypatch.setattr(g, "fetch_page", fake_fetch)
    return served, offsets


@pytest.fixture
def raw(tmp_path, monkeypatch):
    monkeypatch.setattr(g, "RAW_DATA_DIR", tmp_path)
    monkeypatch.setattr(g.time, "sleep", lambda _: None)
    return tmp_path


def test_course_coupee_entre_deux_pages_est_recollee(pages):
    served, offsets = pages
    served += [page([race(1, "a", "b"), race(2, "c")], 5), page([race(2, "d", "e")], 5)]

    races = g.get_all("2023/results")

    assert [len(r["Results"]) for r in races] == [2, 3]
    assert offsets == [0, 100]


def test_reponse_incomplete_refusee(pages):
    served, _ = pages
    served += [page([race(1, "a", "b")], 5), page([], 5)]
    with pytest.raises(g.IngestionError, match="2 éléments collectés pour 5 attendus"):
        g.get_all("2023/results")


def test_total_modifie_pendant_la_collecte_refuse(pages):
    served, _ = pages
    served += [page([race(1, "a")], 3), page([race(1, "b")], 4)]
    with pytest.raises(g.IngestionError, match="total modifié"):
        g.get_all("2023/results")


def test_reponse_sans_la_structure_attendue_refusee(pages):
    served, _ = pages
    served.append({"error": "maintenance"})
    with pytest.raises(g.IngestionError, match="Réponse inattendue"):
        g.get_all("2023/results")


@pytest.mark.parametrize("year, expected", [
    (1950, {"results", "standings/drivers"}),
    (1958, {"results", "standings/drivers", "standings/constructors"}),
    (1994, {"results", "standings/drivers", "standings/constructors", "qualifying"}),
    (2021, {"results", "standings/drivers", "standings/constructors", "qualifying", "sprint"}),
])
def test_ressources_attendues_selon_la_saison(year, expected):
    folders = {path.rsplit("_", 1)[0] for path in g.season_targets(year)}
    found = {f if f.startswith("standings") else f.split("/")[0] for f in folders}
    assert found == expected


def test_saison_en_echec_n_ecrit_aucun_fichier(raw, monkeypatch):
    """Les résultats arrivent, le classement échoue : rien n'est gardé pour cette saison, l'autre est complète."""
    def fake_get_all(endpoint):
        if endpoint == "seasons":
            return [{"season": "1950"}, {"season": "1951"}]
        if endpoint == "1951/driverstandings":
            raise g.IngestionError("coupure")
        return [{"endpoint": endpoint}]

    monkeypatch.setattr(g, "get_all", fake_get_all)
    with pytest.raises(g.IngestionError, match="1951"):
        g.run_main_ingestion(refresh_years=[])

    assert not list(raw.rglob("*_1951.json"))
    assert (raw / "results" / "results_1950.json").exists()
    assert (raw / "standings" / "drivers_1950.json").exists()


def test_saison_archivee_non_retelechargee(raw, monkeypatch):
    asked = []

    def fake_get_all(endpoint):
        asked.append(endpoint)
        return [{"season": "1950"}] if endpoint == "seasons" else []

    monkeypatch.setattr(g, "get_all", fake_get_all)
    g.run_main_ingestion(refresh_years=[])
    asked.clear()
    g.run_main_ingestion(refresh_years=[])
    assert asked == ["seasons"]


def test_ecriture_atomique(raw):
    g.save_raw_json([{"nom": "Pérez"}], "results/results_2023")
    assert json.loads((raw / "results" / "results_2023.json").read_text(encoding="utf-8")) == [{"nom": "Pérez"}]
    assert not list(raw.rglob("*.tmp"))
