# Réseau Vélib' et théorie des graphes (SAE 2.02)

Projet académique de BUT Informatique (SAE 2.02, semestre 2). Il applique des notions de théorie des graphes à un jeu de données réel : la liste des stations Vélib' de Paris et de sa proche banlieue (données Open Data, 1471 stations, avec leurs coordonnées GPS).

Il s'agit d'un exercice pédagogique. Ce n'est pas un outil utilisé par Vélib' ni par la Ville de Paris.

![Carte générée par le script : les stations et leur triangulation](docs/capture-carte.png)

## Essayer l'API en trois commandes

Le dossier `demo-api/` expose le graphe en HTTP avec FastAPI : chercher une station, voir ses voisines, et relier les stations proches avec l'algorithme de Jarník-Prim de `graphe.py`, pondéré cette fois par la distance réelle.

```bash
pip install -r demo-api/requirements.txt
cd demo-api
uvicorn app:app
```

Ouvrir `http://127.0.0.1:8000/docs`, choisir un appel, « Try it out », puis « Execute ».

![Réponse réelle de l'API : huit stations autour de Bastille reliées par 1 716 m](docs/capture-api-reponse.png)

| Appel | Réponse |
|---|---|
| `GET /stations?q=bastille` | les stations dont le nom contient le texte |
| `GET /stations/{code}` | la station, son degré et ses voisines avec leur distance |
| `GET /reseau-minimal?depart={code}&taille=12` | l'arbre couvrant de poids minimal des stations les plus proches |
| `GET /sante` | l'état du service |

Tests : `pip install pytest httpx`, puis `pytest` dans `demo-api/`. L'API a été ajoutée en décembre 2026, écrite avec un assistant de code à partir de la classe `graphe` de la SAE.

## Ce que fait le code

- **Structure de graphe** (`Code/graphe.py`) : classe `graphe` en liste d'adjacence pondérée, écrite à la main, avec une pile pour le parcours en profondeur, l'ordre, le degré, la matrice d'adjacence et l'algorithme de Jarník-Prim pour l'arbre couvrant de poids minimum.
- **Graphe de proximité** (`Code/test.py`) : lecture du fichier JSON des stations, triangulation de Delaunay des positions avec SciPy, puis construction d'un graphe dont les sommets sont les stations et les arêtes les côtés des triangles (toutes de poids 1).
- **Indice de répartition** : pour chaque station, un indice calculé à partir de son degré dans le graphe, comparé à la valeur de référence 6 (le degré moyen d'une triangulation plane est proche de 6). Le terme lié à la capacité est prévu dans la formule mais neutralisé (`alpha = 1`).
- **Visualisation** : carte HTML interactive générée avec Folium (stations et triangulation), enregistrée dans `Code/map.html`.

## Périmètre

- L'algorithme de Jarník-Prim est implémenté dans `graphe.py`. `demo-api/` l'applique aux stations proches d'un point ; `test.py`, lui, ne l'applique pas au graphe des stations : les arêtes y ont toutes le même poids et la carte affiche la triangulation, pas un arbre couvrant.
- Dans `test.py`, les stations ne sont pas reliées par une distance réelle : le poids des arêtes y est fixé à 1. Dans `demo-api/`, les poids sont des distances à vol d'oiseau ; les arêtes du bord de la triangulation peuvent relier des stations éloignées.
- Dans l'instantané, la capacité vaut 0 pour 1366 stations sur 1471 : elle est donc peu exploitable, ce qui explique en partie que son terme soit neutralisé dans l'indice.

## Structure du dépôt

```text
Projet_graphe-main/
  station_information.json   instantané des stations (mars 2025)
  Code/
    graphe.py                classe graphe, pile, parcours, Jarník-Prim
    test.py                  Delaunay, graphe de proximité, indice, carte
    map.html                 carte générée (environ 2 Mo)
```

## Lancer le projet

Prérequis : Python 3 et les dépendances de `requirements.txt`.

```bash
pip install -r requirements.txt
cd Projet_graphe-main/Code
python test.py
```

Le script affiche l'indice de répartition de chaque station et régénère `map.html`, à ouvrir dans un navigateur (les bibliothèques Leaflet et Bootstrap de la carte sont chargées depuis des CDN, une connexion internet est donc nécessaire pour l'affichage). Exécution vérifiée avec Python 3.11.

Pour essayer Jarník-Prim sur un petit graphe :

```python
from graphe import graphe

g = graphe()
for s in "ABCD":
    g.ajouter_sommet(s)
g.ajouter_arete("A", "B", 2)
g.ajouter_arete("B", "C", 1)
g.ajouter_arete("C", "D", 5)
g.ajouter_arete("A", "D", 9)
print(g.Jarnik_Prim("A"))   # sommets, arêtes retenues, poids total (8)
```

## Technologies

Python 3, SciPy (triangulation de Delaunay), pandas et NumPy (lecture et traitement des données), Matplotlib, Folium (carte).

## Données

Le fichier `station_information.json` est un extrait de la liste des stations Vélib' publiée en Open Data (format GBFS) : identifiant, nom, latitude, longitude et capacité (renseignée à 0 pour la plupart des stations). Il date de mars 2025 et n'est pas mis à jour.

## Licence

MIT, voir [LICENSE](LICENSE).
