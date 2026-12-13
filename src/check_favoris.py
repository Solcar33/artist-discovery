from deezer import search_artist
from profil import get_profile

for nom, nb in get_profile()["top"]:
    trouve = search_artist(nom)
    if trouve is None:
        print(f"INTROUVABLE : {nom}")
    elif trouve["name"].lower() != nom.lower():
        print(f"DIFFÉRENT : {nom} -> {trouve['name']}")
print("Vérification terminée")