<div align="center">

# JAMBAR F1

**Toute l'histoire de la Formule 1, de 1950 à aujourd'hui, collectée, vérifiée et rendue explorable.**

### [Ouvrir le site : jambar-f1.pages.dev](https://jambar-f1.pages.dev/)

[English](https://jambar-f1.pages.dev/?lang=en), [العربية](https://jambar-f1.pages.dev/?lang=ar), [Español](https://jambar-f1.pages.dev/?lang=es), [Français](https://jambar-f1.pages.dev/?lang=fr), [Português](https://jambar-f1.pages.dev/?lang=pt)

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/fiches-24-sombre.webp"><img alt="Les fiches : une monoplace en 3D ouverte pièce par pièce, et autour d'elle les six thèmes, pilotes, écuries, duel, circuits, saisons et de pilote en pilote ; toucher une pièce ouvre son thème" src="docs/fiches-24.webp"></picture>

| 1 172 | 26 007 | 793 | 275 | 26 | 5 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| Grands Prix | résultats | pilotes | contrôles officiels | circuits en 3D | langues |

![Python](https://img.shields.io/badge/Python-3776AB)
![pandas](https://img.shields.io/badge/pandas-150458)
![JavaScript](https://img.shields.io/badge/JavaScript-444444)
![three.js](https://img.shields.io/badge/three.js-222222)
![Blender](https://img.shields.io/badge/Blender-2B4C7E)
[![CI](https://github.com/MamadouLamineDiamban/jambar-f1/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/MamadouLamineDiamban/jambar-f1/actions/workflows/ci.yml)

</div>

**Sommaire** : [le site en images](#le-site-en-images), [le stack technique](#le-stack-technique), [ce que disent les données](#ce-que-disent-les-données), [le code](#le-code), [les sources](#sources)

## Le site en images

### Une brique par Grand Prix

Chaque Grand Prix depuis 1950 est une brique posée sur son circuit. Six thèmes au choix : au survol, le graphique change et les briques concernées prennent la couleur de l'écurie.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/vue-ensemble-23-sombre.webp"><img alt="Vue d'ensemble : à droite, un globe où chaque Grand Prix est une brique à la couleur de l'écurie gagnante ; à gauche, 44 % des victoires depuis la pole et des rubans de la place de départ à l'écurie" src="docs/vue-ensemble-23.webp"></picture>

### Une course devient une tour

Le circuit monte d'un étage à chaque tour de piste, à la couleur du pilote en tête. Un bouton rejoue la course, et la tour se construit sous les voitures.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/course-tour-3-sombre.webp"><img alt="Abu Dhabi 2026 en tour : un étage par tour de piste, à la couleur du pilote en tête, les voitures au sommet et la frise de la course dessous" src="docs/course-tour-3.webp"></picture>

### Un moteur pour les records

Le V6 s'ouvre sur place. Chaque piston porte le chiffre d'un record et mène à sa famille.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/records-23-sombre.webp"><img alt="Les records : un moteur V6 ouvert en 3D, six pistons pour six familles, le chiffre du record peint sur chacun : 106 victoires pour Hamilton, 10 de suite pour Verstappen" src="docs/records-23.webp"></picture>

### Un tour de circuit, en trois vues

Un tour réel, mesuré sur la voiture : virage à venir, vitesse, rapport, frein et DRS.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/suivi-voiture-15-sombre.webp"><img alt="Tour de Spa-Francorchamps en 3D, vu de derrière la voiture : virage à venir, vitesse, rapport, frein, DRS, plan du circuit et choix entre trois vues" src="docs/suivi-voiture-15.webp"></picture>

Le même tour se regarde aussi au-dessus du cockpit ou à la place du pilote.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/cockpit-2-sombre.webp"><img alt="Le même tour depuis le cockpit : le volant et son afficheur aux vraies valeurs, les rétroviseurs qui reflètent la piste derrière" src="docs/cockpit-2.webp"></picture>

Un décor propre à chacun des 26 circuits.

<img alt="Le tour en 3D à Interlagos derrière la voiture, à Monaco au-dessus du cockpit, à Monza dans le cockpit et à Singapour de nuit" src="docs/suivi-voiture-16.webp">

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/circuit-spa-7-sombre.webp"><img alt="Spa-Francorchamps en relief, coloré selon la vitesse, avec le nom des virages" src="docs/circuit-spa-7.webp"></picture>

### Une saison en une minute

Tout un championnat devient une course. Les six premiers foncent vers le globe, et l'écart entre les voitures est l'écart en points. Au-dessus de chacune roule une petite étiquette : rang, points et retard sur le premier. Un pilote qui entre parmi les six arrive par l'arrière, celui qui en sort se laisse dépasser. À droite défilent le vainqueur, le podium, la pole, le meilleur tour, les abandons et le fait marquant. Les 77 saisons sont là, avec le barème et les résultats retenus à l'époque.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/saison-minute-6-sombre.webp"><img alt="La saison 2021 en une minute, après Sochi : six monoplaces roulent vers le globe, chacune avec son étiquette, rang, photo, points et écart ; Hamilton 2 points devant Verstappen" src="docs/saison-minute-6.webp"></picture>

### Les pilotes, un par un

Chaque fiche suit le même plan. Le portrait du pilote apparaît derrière la voiture, à la couleur de son écurie, et une barre par Grand Prix l'entoure. Six blocs s'ouvrent sur place, chacun avec son dessin.

Le duel met deux pilotes face à face, sur toute leur carrière puis sur leurs seules courses communes.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/duel-19-sombre.webp"><img alt="Duel entre Senna et Prost" src="docs/duel-19.webp"></picture>

Une carrière sur le globe : un bloc par victoire, posé sur sa ville.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/carriere-globe-3-sombre.webp"><img alt="La carrière d'Ayrton Senna sur le globe : un bloc par victoire, posé sur sa ville, et une frise des 41 victoires" src="docs/carriere-globe-3.webp"></picture>

De coéquipier en coéquipier, deux pilotes qui n'ont jamais couru ensemble finissent reliés : entre deux portraits, l'écurie partagée et l'année.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/coequipiers-5-sombre.webp"><img alt="De Senna à Verstappen par quatre coéquipiers : six portraits alignés, l'écurie partagée écrite entre deux pilotes, et leurs voitures côte à côte sur la piste, de 1994 à 2024" src="docs/coequipiers-5.webp"></picture>

### Une affiche pour chaque page

Le bouton de partage dessine une affiche de la page ouverte : pilote, écurie, circuit, saison, Grand Prix ou duel. La monoplace, rendue dans Blender, prend la couleur de l'écurie, et l'image se compose dans le navigateur en une demi-seconde.

<img alt="Trois affiches à partager : Ayrton Senna, Spa et Abu Dhabi 2021, une monoplace à la couleur de l'écurie, le logo JAMBAR F1 peint sur la piste à côté d'elle" src="docs/affiches-2.webp">

### Le monde des Grands Prix

78 circuits, dans 34 pays. On zoome du monde entier jusqu'au tracé, et chaque mesure change la carte.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/globe-8-sombre.webp"><img alt="Le globe des circuits : Monza en tête, avec 76 victoires" src="docs/globe-8.webp"></picture>

### Revivre un Grand Prix

Les 1 172 Grands Prix depuis 1950, un par un. À partir de 1996, la course est rejouée tour par tour : les voitures sur le circuit, l'écart entre les deux premiers, qui a mené, les passages au stand, les places gagnées. Avant, la grille, l'arrivée, et le tour et la raison de chaque abandon.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/places-2-sombre.webp"><img alt="Les places de chaque pilote, du départ à l'arrivée : un bloc à cinq moments de la course, reliés par des rubans aux couleurs des écuries" src="docs/places-2.webp"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/grand-prix-1988-5-sombre.webp"><img alt="Suzuka 1988 : la grille, les 26 voitures au départ, les places gagnées et les abandons, tour après tour" src="docs/grand-prix-1988-5.webp"></picture>

Chaque jour, une course mystère : un Grand Prix rejoué sans noms ni année, six essais, et chaque indice s'ouvre contre un essai.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/course-mystere-3-sombre.webp"><img alt="La course mystère : Suzuka rejoué sans noms, trois indices ouverts, trois autres à ouvrir contre un essai" src="docs/course-mystere-3.webp"></picture>

### Les circuits à travers les époques

Trois meilleurs tours de qualifications partent ensemble, sur 13 circuits.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/trois-epoques-1-sombre.webp"><img alt="Interlagos, trois époques : Senna 1994, Schumacher 2006 et Hamilton 2018 sur le même tour, et l'écart entre eux sur la piste" src="docs/trois-epoques-1.webp"></picture>

Une frise des années remet chaque ancien tracé à l'échelle, autour du circuit d'aujourd'hui.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/traces-2-sombre.webp"><img alt="Le Nürburgring à travers les années : la grande boucle de 1951, 22,8 km, et le circuit de 2020 à la même échelle" src="docs/traces-2.webp"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/fiche-spa-15-sombre.webp"><img alt="Fiche de Spa-Francorchamps : tracé en relief, vainqueurs, écuries, vitesse sur le tour" src="docs/fiche-spa-15.webp"></picture>

### Les records

83 classements rangés en six familles : carrière, séries, âges, saison, malchance, équipes. Chaque record prend la forme qui lui va : des chaînes, une échelle des âges, des anneaux.

Le meilleur pilote de tous les temps, selon ses propres critères : huit mesures à cocher, un classement refait aussitôt.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/meilleur-3-sombre.webp"><img alt="Le meilleur, selon toi : une pile de blocs par pilote, un bloc par critère, Hamilton devant Fangio et Schumacher" src="docs/meilleur-3.webp"></picture>

Les records à portée comparent chaque pilote en activité au suivant du classement de tous les temps.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/records-a-portee-3-sombre.webp"><img alt="Les records à portée : Norris à une victoire de Button, deux monoplaces en 3D presque côte à côte, et chaque pilote en activité derrière celui qu'il peut rejoindre" src="docs/records-a-portee-3.webp"></picture>

### Refaire l'histoire

Et si un autre pilote avait gagné ? On choisit une course, puis son vainqueur, et le championnat se recalcule avec le règlement de l'époque. En 2016, une seule panne a coûté le titre à Hamilton.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/et-si-3-sombre.webp"><img alt="Et si Hamilton avait gagné à Sepang en 2016 ? La course rangée derrière la ligne, et le championnat recalculé : Hamilton champion à la place de Rosberg" src="docs/et-si-3.webp"></picture>

Les points d'aujourd'hui s'appliquent à toutes les saisons d'avant 2010. Sept titres changent de mains, dont celui de 1988, qui passe de Senna à Prost.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/points-1988-4-sombre.webp"><img alt="La saison 1988 avec les points d'aujourd'hui : Prost champion à la place de Senna" src="docs/points-1988-4.webp"></picture>

### Un copilote qui répond avec des chiffres

Il s'ouvre depuis n'importe quelle page et comprend les mots de tous les jours. Il répond uniquement avec des chiffres calculés sur les données du site, et il connaît le règlement et les raisons de ses changements.

<img alt="Le copilote ouvert à côté du globe, avec quatre questions pour commencer" src="docs/copilote-accueil-1.webp">

<img alt="Le copilote compare Senna et Prost, à côté de leurs deux monoplaces" src="docs/copilote-duel-1.webp">

<img alt="Le copilote donne le podium d'Abu Dhabi 2021, à côté de la course rejouée" src="docs/copilote-podium-3.webp">

<img alt="Le copilote explique pourquoi les ravitaillements ont été interdits, à côté de la fiche de Ferrari" src="docs/copilote-regle-1.webp">

### Cinq langues, copilote compris

Chaque texte et chaque réponse du copilote sont traduits, avec les nombres et les dates au format de chaque langue. En arabe, toute la page passe de droite à gauche.

<img alt="Le copilote en arabe : qui a le plus gagné à Monaco ?" src="docs/copilote-ar-6.webp">

| English | Español | Português |
|:-:|:-:|:-:|
| <img alt="Le copilote en anglais : qui a le plus gagné à Spa ?" src="docs/copilote-en-6.webp"> | <img alt="Le copilote en espagnol : combien de victoires pour Alonso ?" src="docs/copilote-es-6.webp"> | <img alt="Le copilote en portugais : combien de victoires pour Senna ?" src="docs/copilote-pt-6.webp"> |

### Des graphiques qui se répondent

Chaque thème du globe ouvre son graphique en grand, et une sélection se répercute sur tous les autres.

**Les années.** Plus un bloc est haut, plus il y a de victoires. Un ruban suit un pilote d'une année à la suivante, et une coupe désigne le champion du monde.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/annees-8-sombre.webp"><img alt="Les cinq premiers de chaque année, reliés par des rubans" src="docs/annees-8.webp"></picture>

**Les séries.** Les plus longues suites de victoires, circuit après circuit, et la course qui les a arrêtées.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/series-8-sombre.webp"><img alt="Les plus longues séries de victoires, avec le drapeau et le nom de chaque circuit" src="docs/series-8.webp"></picture>

<details>
<summary><b>Six autres graphiques</b></summary>

<br>

**Le détail.** Un clic sur un bloc ouvre l'année du pilote, course par course : ici, les 19 victoires de Max Verstappen en 2023.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/detail-7-sombre.webp"><img alt="L'année 2023 de Max Verstappen, course par course, ouverte sur le graphique" src="docs/detail-7.webp"></picture>

**Les pilotes.** Leur carrière saison par saison, avec les titres et la part des départs gagnés. Les 793 pilotes sont accessibles.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/carrieres-7-sombre.webp"><img alt="Les carrières des cinq pilotes les plus victorieux" src="docs/carrieres-7.webp"></picture>

**Côte à côte.** Sept mesures en face l'une de l'autre, et un ruban qui suit le même pilote de l'une à l'autre.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/cote-a-cote-6-sombre.webp"><img alt="Les meilleurs pilotes comparés sur sept mesures, reliés par des rubans" src="docs/cote-a-cote-6.webp"></picture>

**Les champions.** Les 77 titres mondiaux, à la couleur de l'écurie de l'année.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/champions-6-sombre.webp"><img alt="Tous les champions du monde depuis 1950 et leurs années de titre" src="docs/champions-6.webp"></picture>

**Les départs.** D'où partent les victoires, et à quelles écuries elles profitent.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/departs-7-sombre.webp"><img alt="Des places de départ aux écuries victorieuses" src="docs/departs-7.webp"></picture>

**Tous les chiffres.** Le recordman de chaque mesure.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/chiffres-6-sombre.webp"><img alt="Le détenteur du record pour chaque mesure" src="docs/chiffres-6.webp"></picture>

</details>

### Tout retrouver, sur grand écran comme sur téléphone

Pilotes, écuries, duels, circuits et saisons, chacun avec sa liste complète et sa recherche.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/fiche-senna-20-sombre.webp"><img alt="Fiche d'Ayrton Senna : portrait derrière la monoplace, une barre par Grand Prix autour d'elle, et six affiches aux couleurs de ses écuries" src="docs/fiche-senna-20.webp"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/fiches-circuits-12-sombre.webp"><img alt="La liste des circuits, avec le tracé choisi à côté" src="docs/fiches-circuits-12.webp"></picture>

Les quatre onglets existent aussi en page classique, à faire défiler, un graphique par ligne.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MamadouLamineDiamban/jambar-f1/master/docs/tableau-de-bord-4-sombre.webp"><img alt="Monza en tableau de bord : tous les vainqueurs du circuit, de 1950 à 2026" src="docs/tableau-de-bord-4.webp"></picture>

Sur téléphone, une carte par graphique, à la couleur du meneur : un grand chiffre, une phrase, un dessin.

| English | Español | Português |
|:-:|:-:|:-:|
| <img alt="Les années sur téléphone, en anglais" src="docs/telephone-en-13.webp"> | <img alt="Les pilotes sur téléphone, en espagnol" src="docs/telephone-es-12.webp"> | <img alt="Les plus longues séries sur téléphone, en portugais" src="docs/telephone-pt-13.webp"> |

<details>
<summary>Photos des pilotes : Wikimedia Commons</summary>

<br>

<sub>[Fernando Alonso](https://commons.wikimedia.org/wiki/File:Alonso,_2005_San_Marino_Grand_Prix_Podium.JPG), [Andrea Kimi Antonelli](https://commons.wikimedia.org/wiki/File:2026-08-23_Motorsport,_Formel_1,_Gro%C3%9Fer_Preis_der_Niederlande_2026_STP_3010_%28cropped2%29.jpg), [Alberto Ascari](https://commons.wikimedia.org/wiki/File:Grote_Prijs_Nederlandse_autoraces_Zandvoort._Winnaar_Askari_en_Z._K._M._de_Prins,_Bestanddeelnr_905-2688_%28cropped%29.jpg), [Rubens Barrichello](https://commons.wikimedia.org/wiki/File:BARRICHELLO_Rubens-24x30-1999.jpg), [Gerhard Berger](https://commons.wikimedia.org/wiki/File:Gerhard_Berger_1991USA_%28cropped%29.jpg), [Valtteri Bottas](https://commons.wikimedia.org/wiki/File:Valtteri_Bottas_2019_Formula_One_tests_Barcelona_%28cropped%29.jpg), [Jenson Button](https://commons.wikimedia.org/wiki/File:Jenson_Button_2009.jpg), [Jim Clark](https://commons.wikimedia.org/wiki/File:Jim_Clark_2.jpg), [Juan Manuel Fangio](https://commons.wikimedia.org/wiki/File:Juan_Manuel_Fangio.jpg), [Pierre Gasly](https://commons.wikimedia.org/wiki/File:2019_Formula_One_tests_Barcelona,_Gasly_%2847200027932%29.jpg), [Lewis Hamilton](https://commons.wikimedia.org/wiki/File:Lewis_Hamilton_2022_S%C3%A3o_Paulo_Grand_Prix_%2852498120773%29_%28cropped%29.jpg), [Damon Hill](https://commons.wikimedia.org/wiki/File:Damon_Hill_in_the_paddock_before_the_1993_British_Grand_Prix_%2832873541593%29_%28cropped%29.jpg), [Graham Hill](https://commons.wikimedia.org/wiki/File:Graham_Hill_Bestanddeelnr_924-6564.jpg), [James Hunt](https://commons.wikimedia.org/wiki/File:James_Hunt_Winner_dag.jpg), [Niki Lauda](https://commons.wikimedia.org/wiki/File:Lauda_celebrating_at_1977_Dutch_Grand_Prix_crop.jpg), [Charles Leclerc](https://commons.wikimedia.org/wiki/File:2024-08-25_Motorsport,_Formel_1,_Gro%C3%9Fer_Preis_der_Niederlande_2024_STP_3978_by_Stepro_%28cropped2%29.jpg), [Lando Norris](https://commons.wikimedia.org/wiki/File:2026-08-22_Motorsport,_Formel_1,_Gro%C3%9Fer_Preis_der_Niederlande_2026_STP_2551_%28cropped%29.jpg), [Alain Prost](https://commons.wikimedia.org/wiki/File:Alain_Prost_in_1985_%28cropped%29.jpg), [Sergio Pérez](https://commons.wikimedia.org/wiki/File:2019_Formula_One_tests_Barcelona,_P%C3%A9rez_%2847200017422%29.jpg), [Daniel Ricciardo](https://commons.wikimedia.org/wiki/File:Daniel_Ricciardo,_British_GP_2022_%2852382795735%29_%28cropped%29.jpg), [Nico Rosberg](https://commons.wikimedia.org/wiki/File:Nico_Rosberg_2016_Malaysia_1.jpg), [George Russell](https://commons.wikimedia.org/wiki/File:2026-08-23_Motorsport,_Formel_1,_Gro%C3%9Fer_Preis_der_Niederlande_2026_STP_3019_%28cropped%29.jpg), [Kimi Räikkönen](https://commons.wikimedia.org/wiki/File:Kimi_Raikkonen_2017_Malaysia_2.jpg), [Carlos Sainz](https://commons.wikimedia.org/wiki/File:2019_Formula_One_tests_Barcelona,_Sainz_%2847251966861%29.jpg), [Michael Schumacher](https://commons.wikimedia.org/wiki/File:GP_Imola2005_Podium_%28Michael_Schumacher%29.jpg), [Ralf Schumacher](https://commons.wikimedia.org/wiki/File:Ralf_Schumacher_cropped.jpg), [Ayrton Senna](https://commons.wikimedia.org/wiki/File:Senna_1992_Monaco_cropped_2.jpg), [Jackie Stewart](https://commons.wikimedia.org/wiki/File:Anefo_922-5524_Jackie_Stewart,_Prins_Bernhard_Zandvoort_21.06.1969_crop.jpg), [Max Verstappen](https://commons.wikimedia.org/wiki/File:2024-08-25_Motorsport,_Formel_1,_Gro%C3%9Fer_Preis_der_Niederlande_2024_STP_3973_by_Stepro_%28medium_crop%29.jpg), [Sebastian Vettel](https://commons.wikimedia.org/wiki/File:Sebastian_Vettel_2015_Malaysia_podium_1.jpg) et [Jacques Villeneuve](https://commons.wikimedia.org/wiki/File:Jacques_Villeneuve_at_Mont-Tremblant_2010_01.jpg). Auteur et licence sur la page de chaque fichier.</sub>

</details>

## Le stack technique

```mermaid
flowchart LR
  A[Résultats<br/>depuis 1950] --> C[Collecte]
  B[Télémétrie<br/>26 circuits] --> C
  C --> D[Contrôles<br/>et tables Parquet]
  D --> E[Statistiques<br/>et modèles]
  E --> F[Comparaison aux<br/>références officielles]
  F --> G((Site))
  H[Après chaque<br/>Grand Prix] -.-> C
```

| Étape | Outils | Ce qui a été fait |
|---|---|---|
| **Collecter** | Python, requests, FastF1 | Tous les résultats depuis 1950, 642 528 temps au tour depuis 1996 et la télémétrie de 26 circuits. La source limite le nombre de requêtes par heure : la collecte avance par pages, reprend après une coupure et n'enregistre jamais une réponse incomplète. |
| **Contrôler** | pandera, Parquet, pytest, ruff | 7 schémas vérifient les types, les plages et l'unicité avant l'écriture des tables. 156 tests automatiques, dont les 26 de ce dépôt, sur Python 3.12 et 3.13, à chaque modification. |
| **Valider** | pandas, F1DB, Wikipédia | [275 contrôles](docs/verification.md) contre les références officielles, tous exacts. Vainqueur, pole et meilleur tour des 1 172 Grands Prix comparés un par un à une seconde source, 797 valeurs corrigées. |
| **Calculer** | pandas, NumPy | 83 classements de records, force relative des pilotes course après course (méthode Elo), pic de carrière sur trois saisons. Barème de points unique pour comparer les époques, casses mécaniques retirées des duels entre coéquipiers. |
| **Mettre à jour** | GitHub Actions | Après chaque Grand Prix, tout est collecté, recalculé, comparé à une seconde source, puis le site est ouvert dans un navigateur avant d'être publié. Au moindre écart, rien ne part en ligne. |
| **Afficher** | JavaScript et CSS sans framework, Canvas 2D | Les 26 007 résultats sont filtrés et recalculés dans le navigateur, sans serveur. Les graphiques sont dessinés à la main, sans bibliothèque. |
| **Passer en 3D** | three.js, WebGL, Blender, Poly Haven | Monoplace modélisée pour le site, circuits construits à partir de la trajectoire mesurée. La qualité s'ajuste seule à la machine, et un dessin en 2D prend le relais sans carte graphique. |
| **Répondre** | JavaScript | Un copilote écrit pour le site, qui tourne dans le navigateur, sans IA générative ni service payant. Il reconnaît la question, lance le calcul et montre le résultat. 146 sujets expliqués, plus de 1 600 questions de contrôle. |
| **Traduire** | JavaScript, `Intl` | Près de 3 800 textes par langue. Chaque texte est repéré dans le code, traduit, puis contrôlé : aucune langue n'est publiée incomplète. |
| **Essayer** | Playwright, Chromium | Ordinateur, tablette et téléphone, thèmes clair et sombre, cinq langues, processeur ralenti pour mesurer la fluidité. |
| **Héberger** | Cloudflare Pages | Un site statique, republié à chaque modification. |

**Trois partis pris**

- **Tout ou rien.** Une saison est enregistrée en entier ou pas du tout, et une mise à jour douteuse n'est pas publiée.
- **Deux sources pour chaque fait important.** La première source contenait 797 valeurs fausses : la seconde les a fait apparaître, et chacune est corrigée.
- **Aucun serveur.** Les calculs se font chez le visiteur : le site reste rapide, et une question posée au copilote ne quitte pas son ordinateur.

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

Résultats : [Jolpica](https://github.com/jolpica/jolpica-f1). Télémétrie : [FastF1](https://github.com/theOehrly/Fast-F1). Tracés : [bacinger/f1-circuits](https://github.com/bacinger/f1-circuits), [f1-circuits-svg](https://github.com/julesr0y/f1-circuits-svg) (CC BY 4.0). Longueurs des tracés, engagements et valeurs corrigées : [F1DB](https://github.com/f1db/f1db) (CC BY 4.0). Fond de carte : Natural Earth. Drapeaux : [country-flag-icons](https://github.com/catamphetamine/country-flag-icons). Photos : Wikimedia Commons, créditées sur chaque fiche.

---

Conçu et réalisé de bout en bout par [Mamadou Lamine Diamban](https://github.com/MamadouLamineDiamban), de la collecte des données jusqu'au site. JAMBAR F1 © 2026 Mamadou Lamine Diamban, tous droits réservés ; données Jolpica F1 (CC BY-NC-SA 4.0). Détail dans [LICENSE](LICENSE).
