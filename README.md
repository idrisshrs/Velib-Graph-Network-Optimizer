# SAE 2.02 - Optimisation du réseau Vélib' avec la théorie des graphes

## Présentation

Projet académique réalisé dans le cadre du BUT Informatique à partir de données Open Data Paris.

L'objectif est de modéliser un ensemble de stations Vélib' sous forme de graphe puis d'étudier un raccordement minimisant la distance totale tout en conservant la connectivité du réseau.

Ce dépôt contient le code et les données utilisés pour le projet. Il s'agit d'un travail académique et non d'un système exploité par Vélib' ou la Ville de Paris.

## Concepts étudiés

- modélisation d'un réseau sous forme de graphe ;
- triangulation de Delaunay pour construire un graphe de proximité ;
- arbre couvrant de poids minimum ;
- algorithme de Kruskal ;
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
