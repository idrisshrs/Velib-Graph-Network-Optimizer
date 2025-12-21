# SAE 2.02 : Optimisation du Réseau Vélib' (Théorie des Graphes)

## Présentation du Projet
Ce projet, réalisé dans le cadre du module "Exploration Algorithmique", a pour but de résoudre une problématique d'optimisation de réseau en utilisant des données réelles (Open Data Paris).

L'objectif est de modéliser le réseau des stations Vélib' sous forme de graphe pour proposer un plan de raccordement optimal (minimisation des coûts de câblage) tout en garantissant la connectivité de l'ensemble.

## Concepts Algorithmiques
Le projet repose sur l'implémentation de structures de données avancées et d'algorithmes de recherche opérationnelle :

1.  **Modélisation Spatiale (Triangulation de Delaunay) :**
    Construction d'un graphe de proximité pour définir les liaisons possibles entre les stations sans croisement inutile, créant ainsi une structure triangulaire optimisée.

2.  **Arbre Couvrant de Poids Minimum (ACPM) :**
    Application de l'algorithme de **Kruskal** pour identifier le sous-ensemble d'arêtes qui connecte toutes les stations avec la distance totale la plus faible possible.

3.  **Structures de Données :**
    Utilisation de listes d'adjacence pour une gestion efficace de la mémoire et des temps de traitement du graphe.

## Stack Technique
* **Langage :** Python 3
* **Visualisation :** Librairie Folium (Cartographie interactive des résultats)
* **Format de Données :** JSON (Parsing de données géolocalisées)
* **Mathématiques :** Calcul de distances géodésiques et géométrie algorithmique

## Fonctionnalités de l'Application
* Importation et nettoyage des données brutes des stations Vélib'.
* Génération du graphe des connexions possibles via Delaunay.
* Calcul de l'arbre couvrant minimum (Optimisation).
* Export des résultats sous forme de carte HTML interactive permettant de visualiser le réseau final.

---
*Projet académique démontrant la capacité à appliquer des concepts mathématiques complexes à des problèmes d'ingénierie réels.*
