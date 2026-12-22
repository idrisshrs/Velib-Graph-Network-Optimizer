"""API de démonstration autour du réseau Vélib' : la classe `graphe` et l'algorithme de Jarník-Prim du projet, exposés en HTTP.

Données : instantané Open Data de mars 2025. Ce n'est pas un service de Vélib' et il ne donne pas la disponibilité en direct.
"""
import json
import sys
from math import asin, cos, radians, sin, sqrt
from pathlib import Path

from fastapi import FastAPI, HTTPException, Path as Chemin, Query
from fastapi.responses import RedirectResponse

ICI = Path(__file__).parent
sys.path.append(str(ICI.parent / "Projet_graphe-main" / "Code"))
from graphe import graphe  # noqa: E402  (la classe écrite pour la SAE 2.02)

DONNEES = json.loads((ICI / "donnees.json").read_text(encoding="utf-8"))
STATIONS = {code: {"code": code, "nom": nom, "lat": lat, "lon": lon} for code, nom, lat, lon in DONNEES["stations"]}
CODES = [s[0] for s in DONNEES["stations"]]


def distance_m(a: dict, b: dict) -> int:
    """Distance à vol d'oiseau (formule de haversine), en mètres."""
    la1, lo1, la2, lo2 = map(radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    h = sin((la2 - la1) / 2) ** 2 + cos(la1) * cos(la2) * sin((lo2 - lo1) / 2) ** 2
    return round(2 * 6_371_000 * asin(sqrt(h)))


RESEAU = graphe()
for code in CODES:
    RESEAU.ajouter_sommet(code)
for i, j in DONNEES["aretes"]:
    RESEAU.ajouter_arete(CODES[i], CODES[j], distance_m(STATIONS[CODES[i]], STATIONS[CODES[j]]))

app = FastAPI(
    title="Réseau Vélib' : démo de graphes",
    version="1.0",
    description=(
        "Démonstration d'un projet de BUT Informatique (SAE 2.02) par Idriss Haroussi. "
        "Le réseau des stations est un graphe construit par triangulation de Delaunay, avec une classe écrite à la main. "
        "Ouvrez un appel, puis « Try it out » et « Execute ». Données Open Data de mars 2025, sans disponibilité en direct. "
        "[Code source](https://github.com/idrisshrs/Velib-Graph-Network-Optimizer)."
    ),
)


def station_ou_404(code: str) -> dict:
    if code not in STATIONS:
        raise HTTPException(status_code=404, detail=f"Station inconnue : {code}. Cherchez un code avec /stations.")
    return STATIONS[code]


@app.get("/", include_in_schema=False)
def accueil():
    return RedirectResponse("/docs")


@app.get("/stations", summary="Chercher des stations par leur nom")
def chercher(q: str = Query("Bastille", min_length=2, max_length=60), limite: int = Query(10, ge=1, le=30)):
    trouvees = [s for s in STATIONS.values() if q.casefold() in s["nom"].casefold()]
    return {"total": len(trouvees), "stations": trouvees[:limite]}


@app.get("/stations/{code}", summary="Une station et ses voisines dans le graphe")
def voisines(code: str = Chemin(..., examples=["12150"], description="Code d'une station, trouvé avec /stations")):
    station = station_ou_404(code)
    proches = [{**STATIONS[v], "distance_m": distance_m(station, STATIONS[v])} for v in RESEAU.DonneSommetsAdjacents(code)]
    return {**station, "degre": RESEAU.DonneDegre(code), "voisines": sorted(proches, key=lambda s: s["distance_m"])}


@app.get("/reseau-minimal", summary="Relier les stations autour d'un point avec le moins de longueur possible")
def reseau_minimal(depart: str = Query(..., examples=["12150"], description="Code d'une station, par exemple 12150 (Bastille)"), taille: int = Query(12, ge=2, le=30)):
    """Prend les `taille` stations les plus proches du départ et applique l'algorithme de Jarník-Prim (arbre couvrant de poids minimal)."""
    centre = station_ou_404(depart)
    codes = sorted(STATIONS, key=lambda c: distance_m(centre, STATIONS[c]))[:taille]
    local = graphe()
    for c in codes:
        local.ajouter_sommet(c)
    for i, a in enumerate(codes):
        for b in codes[i + 1:]:
            local.ajouter_arete(a, b, distance_m(STATIONS[a], STATIONS[b]))
    _, arbre, total = local.Jarnik_Prim(depart)
    return {
        "depart": centre,
        "stations": len(codes),
        "longueur_totale_m": total,
        "liaisons": [{"de": STATIONS[a]["nom"], "a": STATIONS[b]["nom"], "distance_m": d} for a, b, d in arbre],
    }


@app.get("/sante", summary="Vérifier que le service répond")
def sante():
    return {"statut": "ok", "stations": len(STATIONS), "liaisons": len(DONNEES["aretes"])}
