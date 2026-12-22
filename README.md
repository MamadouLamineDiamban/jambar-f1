<div align="center">

# JAMBAR F1

**Toute l'histoire de la Formule 1, de 1950 à 2026, collectée, vérifiée et rendue explorable.**

![Python](https://img.shields.io/badge/Python-3776AB)
![pandas](https://img.shields.io/badge/pandas-150458)
![JavaScript](https://img.shields.io/badge/JavaScript-444444)
[![CI](https://github.com/MamadouLamineDiamban/jambar-f1/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/MamadouLamineDiamban/jambar-f1/actions/workflows/ci.yml)

### [Ouvrir le site : jambar-f1.pages.dev](https://jambar-f1.pages.dev/)

[English](https://jambar-f1.pages.dev/?lang=en), [العربية](https://jambar-f1.pages.dev/?lang=ar), [Español](https://jambar-f1.pages.dev/?lang=es), [Français](https://jambar-f1.pages.dev/?lang=fr), [Português](https://jambar-f1.pages.dev/?lang=pt)

![Vue d'ensemble : un chiffre s'ouvre sur son graphique, et la sélection se répercute partout](docs/vue-ensemble-2.webp)

| 1 172 | 26 037 | 793 | 268 | 26 | 5 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| Grands Prix | résultats | pilotes | contrôles officiels | circuits en 3D | langues |

</div>

## Le site en images

**Le globe.** 78 circuits, du monde entier jusqu'au tracé.

![Globe des circuits, du monde à l'Europe puis à un circuit](docs/globe.webp)

**Les circuits en 3D.** Un tour réel, mesuré sur la voiture : vitesse, freinages, rapports et relief.

![Spa-Francorchamps en 3D, coloré selon la vitesse](docs/circuit-3d.webp)

![Le même tour, vu derrière la voiture](docs/tour-embarque.webp)

**Les fiches.** Pilotes, écuries, circuits et saisons, chacun avec ses repères et son rang dans l'histoire.

![Fiche d'Ayrton Senna](docs/fiche-pilote.webp)

<sub>Photo : [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Senna_1992_Monaco_cropped_2.jpg), auteur et licence sur la page du fichier.</sub>

## La démarche

| Étape | Ce qui a été fait |
|---|---|
| **Collecter** | Historique complet depuis 1950 et télémétrie de 26 circuits, avec reprise sur erreur : une réponse incomplète n'est jamais enregistrée. |
| **Contrôler** | Types, plages et unicité vérifiés avant tout calcul ; tests automatiques à chaque modification. |
| **Valider** | 268 contrôles contre les références officielles : [264 exacts](docs/verification.md), 4 écarts d'un ou deux départs, dus à une ambiguïté de la source et documentés. |
| **Traiter les biais** | Barème de points unique pour comparer les époques, casses mécaniques retirées des duels entre coéquipiers, séries incomplètes signalées. |
| **Modéliser** | Force relative des pilotes, course après course, et pic de carrière sur trois saisons. |
| **Raconter** | Une vue d'ensemble où chaque chiffre s'ouvre sur son graphique, des filtres qui se répercutent partout, des circuits en 3D et un copilote qui ne répond qu'avec des chiffres calculés. |

## Ce que disent les données

- **La fiabilité a changé le sport.** Près d'un engagé sur deux abandonnait dans les années 1950 (48 % en moyenne par saison), contre 12,5 % dans les années 2020.
- **La pole compte de plus en plus.** 38 % des victoires partaient de la pole entre 1950 et 1979, 53 % depuis 2010.
- **À barème égal, Fangio reste au sommet.** Meilleur pic sur trois saisons : Fangio 1954-1956 (20,7 points par course), devant Verstappen 2021-2023 (20,4) et Hamilton 2018-2020 (19,9).

## Le code

Ce dépôt contient la partie qui garantit la qualité des données. Les statistiques, les modèles, la 3D, le copilote et le site sont dans un dépôt privé, que je présente volontiers lors d'un échange.

| Fichier | Rôle |
|---|---|
| [`get_historical_data.py`](src/data/get_historical_data.py) | Collecte par pages, avec reprise. Le nombre de lignes reçues est comparé au total annoncé ; une saison est écrite en entier ou pas du tout. |
| [`process_f1_data.py`](src/data/process_f1_data.py) | Passage du JSON brut à 8 tables Parquet typées. |
| [`schemas.py`](src/data/schemas.py) | Règles de validation, cas historiques compris : dans les années 1950, deux pilotes pouvaient partager une voiture, donc une même place. |
| [`tests/`](tests) | Coupures, réponses incomplètes, doublons et valeurs hors bornes, testés sans réseau à chaque modification. |

```bash
pip install -r requirements-dev.txt
python -m pytest                        # tests, sans réseau
python -m src.data.get_historical_data  # collecte complète, depuis 1950
python -m src.data.process_f1_data      # tables Parquet validées
```

## Sources

Résultats : [Jolpica](https://github.com/jolpica/jolpica-f1). Télémétrie : [FastF1](https://github.com/theOehrly/Fast-F1). Tracés : [bacinger/f1-circuits](https://github.com/bacinger/f1-circuits). Fond de carte : Natural Earth. Drapeaux : [country-flag-icons](https://github.com/catamphetamine/country-flag-icons). Photos : Wikimedia Commons, créditées sur chaque fiche.

---

Conçu et réalisé de bout en bout par [Mamadou Lamine Diamban](https://github.com/MamadouLamineDiamban), de la collecte des données jusqu'au site. JAMBAR F1 © 2026 Mamadou Lamine Diamban, tous droits réservés ; données Jolpica F1 (CC BY-NC-SA 4.0). Détail dans [LICENSE](LICENSE).
