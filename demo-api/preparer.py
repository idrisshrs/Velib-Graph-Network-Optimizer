"""Prépare les données de la démo : stations et arêtes de la triangulation de Delaunay (même construction que Code/test.py).

À relancer seulement si l'instantané des stations change. La démo n'a ensuite besoin ni de SciPy ni de pandas.
"""
import json
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay

ICI = Path(__file__).parent
source = json.loads((ICI.parent / "Projet_graphe-main" / "station_information.json").read_text(encoding="utf-8"))
stations = source["data"]["stations"]

triangles = Delaunay(np.array([[s["lat"], s["lon"]] for s in stations])).simplices
aretes = sorted({tuple(sorted((int(t[i]), int(t[j])))) for t in triangles for i in range(3) for j in range(i + 1, 3)})

(ICI / "donnees.json").write_text(
    json.dumps(
        {"stations": [[str(s["stationCode"]), s["name"], round(s["lat"], 6), round(s["lon"], 6)] for s in stations], "aretes": aretes},
        ensure_ascii=False,
        separators=(",", ":"),
    ),
    encoding="utf-8",
)
print(len(stations), "stations,", len(aretes), "arêtes")
