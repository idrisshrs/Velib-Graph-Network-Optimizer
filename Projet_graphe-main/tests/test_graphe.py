import json
import os
import sys
import unittest

import numpy as np
import scipy.spatial as sp

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "Code"))

from graphe import graphe  # noqa: E402


def graphe_exemple():
    G = graphe()
    for s in "ABCDEFGH":
        G.ajouter_sommet(s)
    for a, b, p in [("A", "B", 2), ("A", "D", 8), ("A", "G", 9), ("B", "F", 1),
                    ("C", "D", 1), ("C", "F", 5), ("C", "H", 2), ("D", "G", 2),
                    ("E", "B", 5), ("E", "G", 3), ("F", "D", 4)]:
        G.ajouter_arete(a, b, p)
    return G


class TestGraphe(unittest.TestCase):
    def test_ordre(self):
        self.assertEqual(graphe_exemple().Ordre(), 8)

    def test_aretes_non_orientees(self):
        G = graphe_exemple()
        self.assertIn("B", G.DonneSommetsAdjacents("A"))
        self.assertIn("A", G.DonneSommetsAdjacents("B"))

    def test_degre(self):
        self.assertEqual(graphe_exemple().DonneDegre("A"), 3)

    def test_degre_sommet_absent(self):
        self.assertEqual(graphe_exemple().DonneDegre("ABSENT"), 0)

    def test_parcours_profondeur(self):
        ordre = graphe_exemple().parcours_profondeur("A")
        self.assertEqual(ordre[0], "A")
        self.assertEqual(sorted(ordre), list("ABCDEFGH"))

    def test_matrice_adjacence_symetrique(self):
        M = graphe_exemple().Matrice_Adjacente()
        self.assertEqual(len(M), 8)
        self.assertTrue(all(M[i][j] == M[j][i] for i in range(8) for j in range(8)))

    def test_prim_poids_minimal(self):
        sommets, arbre, poids = graphe_exemple().Jarnik_Prim("F")
        self.assertEqual(len(sommets), 8)
        self.assertEqual(len(arbre), 7)
        # arbre couvrant minimal : B-F 1, C-D 1, A-B 2, C-H 2, D-G 2, E-G 3, F-D 4
        self.assertEqual(poids, 15)


class TestTriangulationStations(unittest.TestCase):
    def test_triangulation_1471_stations(self):
        chemin = os.path.join(RACINE, "station_information.json")
        with open(chemin, encoding="utf-8") as f:
            stations = json.load(f)["data"]["stations"]
        self.assertEqual(len(stations), 1471)
        points = np.array([[s["lat"], s["lon"]] for s in stations])
        tri = sp.Delaunay(points)

        G = graphe()
        for simplex in tri.simplices:
            for sommet in simplex:
                G.ajouter_sommet(int(sommet))
            for i in range(3):
                for j in range(i + 1, 3):
                    G.ajouter_arete(int(simplex[i]), int(simplex[j]), 1)

        self.assertEqual(G.Ordre(), 1471)
        self.assertEqual(len(G.parcours_profondeur(0)), 1471)
        self.assertEqual(len(tri.simplices), 2925)


if __name__ == "__main__":
    unittest.main(verbosity=2)
