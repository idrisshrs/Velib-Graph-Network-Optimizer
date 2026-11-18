"""Démonstration de l'arbre couvrant minimal (Jarník-Prim) sur le réseau Vélib'.

Construit le graphe de Delaunay des stations, pondère chaque arête par la distance
en kilomètres (formule de haversine), calcule l'arbre avec graphe.Jarnik_Prim, le
compare au résultat de SciPy et écrit une carte `map_acm.html`.

Usage : python demo_acm.py [nombre_de_stations]   (défaut : 1471, soit toutes les stations ; environ 5 s)
"""
import json
import os
import sys
import time

import folium
import numpy as np
import scipy.spatial as sp
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree

from graphe import graphe

DOSSIER = os.path.dirname(os.path.abspath(__file__))
FICHIER = os.path.join(DOSSIER, "..", "station_information.json")


def charger_stations():
    with open(FICHIER, encoding="utf-8") as f:
        donnees = json.load(f)
    return donnees["data"]["stations"]


def haversine_km(a, b):
    lat1, lon1, lat2, lon2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    h = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return float(2 * 6371.0088 * np.arcsin(np.sqrt(h)))


def main(nombre):
    stations = charger_stations()[:nombre]
    points = np.array([[s["lat"], s["lon"]] for s in stations])
    triangulation = sp.Delaunay(points)

    aretes = set()
    for simplexe in triangulation.simplices:
        for i in range(3):
            for j in range(i + 1, 3):
                a, b = sorted((int(simplexe[i]), int(simplexe[j])))
                aretes.add((a, b))

    G = graphe()
    for i in range(len(points)):
        G.ajouter_sommet(i)
    for a, b in aretes:
        G.ajouter_arete(a, b, haversine_km(points[a], points[b]))

    debut = time.perf_counter()
    sommets, arbre, poids = G.Jarnik_Prim(0)
    duree = time.perf_counter() - debut

    lignes, colonnes, valeurs = zip(*[(a, b, haversine_km(points[a], points[b])) for a, b in aretes])
    ref = minimum_spanning_tree(coo_matrix((valeurs, (lignes, colonnes)), shape=(len(points),) * 2))
    ecart = abs(poids - float(ref.sum()))

    print(f"stations: {len(points)}, aretes de Delaunay: {len(aretes)}")
    print(f"Jarnik_Prim: {len(arbre)} aretes, poids total {poids:.3f} km en {duree:.2f} s")
    print(f"SciPy      : {ref.nnz} aretes, poids total {ref.sum():.3f} km, ecart {ecart:.2e} km")
    assert len(arbre) == len(points) - 1, "l'arbre doit avoir n-1 aretes"
    assert ecart < 1e-6, "poids different de la reference SciPy"

    carte = folium.Map(location=points.mean(axis=0).tolist(), zoom_start=12)
    for lat, lon in points:
        folium.CircleMarker([lat, lon], radius=2, color="#1b6ca8").add_to(carte)
    for a, b, _ in arbre:
        folium.PolyLine([points[a].tolist(), points[b].tolist()], color="#c0392b", weight=2).add_to(carte)
    sortie = os.path.join(os.getcwd(), "map_acm.html")
    carte.save(sortie)
    print("carte ecrite:", sortie)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1471)
