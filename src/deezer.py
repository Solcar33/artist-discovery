import time

import requests

BASE_URL = "https://api.deezer.com"
HEADERS = {"User-Agent": "artist-discovery/0.1 (projet d'apprentissage)"}
PAUSE = 0.15  # reste sous la limite d'environ 50 requêtes par 5 secondes


def _appeler(chemin, **params):
    """Appelle l'API publique de Deezer et renvoie le JSON décodé."""
    for _ in range(3):
        reponse = requests.get(
            f"{BASE_URL}/{chemin}", params=params, headers=HEADERS, timeout=10
        )
        time.sleep(PAUSE)
        if reponse.status_code != 200:
            raise RuntimeError(f"Deezer a répondu avec le code {reponse.status_code}")
        data = reponse.json()
        erreur = data.get("error")
        if erreur and erreur.get("code") == 4:  # quota dépassé : on patiente
            time.sleep(5)
            continue
        if erreur:
            raise RuntimeError(
                f"Erreur Deezer {erreur.get('code')} : {erreur.get('message', '')}"
            )
        return data
    raise RuntimeError("Deezer : quota dépassé après plusieurs essais")


def search_artist(nom):
    """Cherche un artiste par son nom. Renvoie un dictionnaire, ou None."""
    data = _appeler("search/artist", q=nom, limit=5)
    resultats = data.get("data", [])
    for artiste in resultats:
        if artiste["name"].lower() == nom.lower():
            return artiste  # correspondance exacte du nom
    return resultats[0] if resultats else None


def get_related_artists(artist_id, limit=20):
    """Renvoie la liste des artistes associés, dans l'ordre de Deezer."""
    data = _appeler(f"artist/{artist_id}/related", limit=limit)
    return data.get("data", [])


def get_top_album(artist_id):
    """Renvoie l'album le plus apprécié (nombre de fans), ou None."""
    data = _appeler(f"artist/{artist_id}/albums", limit=100)
    albums = [a for a in data.get("data", []) if a.get("record_type") == "album"]
    if not albums:
        return None
    meilleur = max(albums, key=lambda a: a.get("fans", 0))
    return {
        "nom": meilleur["title"],
        "url": meilleur["link"],
        "fans": meilleur.get("fans", 0),
    }


if __name__ == "__main__":
    muse = search_artist("Muse")
    print(muse["name"], muse["id"], muse["nb_fan"])
    print([a["name"] for a in get_related_artists(muse["id"], 5)])
    print(get_top_album(muse["id"]))