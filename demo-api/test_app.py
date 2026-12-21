from fastapi.testclient import TestClient

from app import CODES, RESEAU, STATIONS, app

client = TestClient(app)


def test_sante():
    r = client.get("/sante").json()
    assert r["statut"] == "ok" and r["stations"] == 1471 and r["liaisons"] > 4000


def test_recherche_puis_voisines():
    trouvee = client.get("/stations", params={"q": "bastille"}).json()
    assert trouvee["total"] >= 1
    code = trouvee["stations"][0]["code"]
    r = client.get(f"/stations/{code}").json()
    assert r["degre"] == len(r["voisines"]) >= 2
    assert [v["distance_m"] for v in r["voisines"]] == sorted(v["distance_m"] for v in r["voisines"])


def test_reseau_minimal_est_un_arbre():
    r = client.get("/reseau-minimal", params={"depart": CODES[0], "taille": 15}).json()
    assert len(r["liaisons"]) == 14
    assert r["longueur_totale_m"] == sum(x["distance_m"] for x in r["liaisons"])
    reliees = {x["de"] for x in r["liaisons"]} | {x["a"] for x in r["liaisons"]}
    assert len(reliees) == 15


def test_graphe_connexe():
    assert len(RESEAU.parcours_profondeur(CODES[0])) == len(STATIONS)


def test_entrees_refusees():
    assert client.get("/stations/inconnue").status_code == 404
    assert client.get("/stations", params={"q": "a"}).status_code == 422
    assert client.get("/reseau-minimal", params={"depart": CODES[0], "taille": 500}).status_code == 422
    assert client.get("/", follow_redirects=False).headers["location"] == "/docs"
