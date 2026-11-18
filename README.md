# SAE 2.02 - Optimisation du réseau Vélib' avec la théorie des graphes

## Présentation

Projet académique réalisé dans le cadre du BUT Informatique à partir de données Open Data Paris.

L'objectif est de modéliser un ensemble de stations Vélib' sous forme de graphe puis d'étudier un raccordement minimisant la distance totale tout en conservant la connectivité du réseau.

Ce dépôt contient le code et les données utilisés pour le projet. Il s'agit d'un travail académique et non d'un système exploité par Vélib' ou la Ville de Paris.

## Concepts étudiés

- modélisation d'un réseau sous forme de graphe ;
- triangulation de Delaunay pour construire un graphe de proximité ;
- arbre couvrant de poids minimum ;
- algorithme de Jarník-Prim (arbre couvrant minimal) ;
- traitement de données géolocalisées ;
- visualisation cartographique.

## Stack

```text
Python 3
JSON
Folium
Algorithmes de graphes
Données géolocalisées
```

## Contenu du dépôt

```text
Projet_graphe-main/
  Code/
    graphe.py
    test.py
    map.html
  station_information.json
```

## Fonctionnalités

- lecture de données de stations Vélib' ;
- construction et manipulation du graphe ;
- calcul d'une solution de connexion par arbre couvrant ;
- génération d'une visualisation cartographique HTML.

## Positionnement

Ce projet est conservé dans mon portfolio pour illustrer ma pratique de Python, des structures de données et des algorithmes appliqués à un jeu de données réel.

## Exécution et tests

```text
cd Projet_graphe-main
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m unittest discover -s tests -v
cd Code
..\.venv\Scripts\python test.py
```

Le script `test.py` calcule l'indice de répartition des 1471 stations et écrit `map.html` dans le dossier courant. L'algorithme d'arbre couvrant implémenté dans `graphe.py` est celui de Jarník-Prim (`Jarnik_Prim`) ; il est vérifié par `tests/test_graphe.py` mais n'est pas appelé par `test.py`.

## Démonstration de l'arbre couvrant minimal

```text
cd Projet_graphe-main\Code
..\.venv\Scripts\python demo_acm.py
```

Le script construit le graphe de Delaunay des 1471 stations, pondère les arêtes par la distance en kilomètres (haversine), calcule l'arbre avec `Jarnik_Prim`, le compare à celui de SciPy (poids total de 482,682 km, écart inférieur à 1e-12 km sur ce jeu de données) puis écrit la carte `map_acm.html`. Le sujet de la SAÉ cite Kruskal et Prim parmi les algorithmes possibles ; le dépôt implémente Jarník-Prim.
