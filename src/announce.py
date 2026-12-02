import json
import os
from pathlib import Path

SITE_URL = "https://solcar33.github.io/artist-discovery"
CONTENT_DIR = Path("content")


def latest_week():
    """Charge la semaine la plus récente de content/."""
    chemin = max(CONTENT_DIR.glob("*.json"))
    with open(chemin, encoding="utf-8") as f:
        data = json.load(f)
    return chemin.stem, data


def build_message(slug, data):
    """Construit l'annonce : un titre, puis une ligne par artiste."""
    noms = [fiche["nom"] for fiche in data["decouvertes"]]
    proprietaire = os.getenv("GITHUB_REPOSITORY_OWNER", "Solcar33")

    lignes = [
        f"# Découvertes de la semaine {slug} : {', '.join(noms)}",
        "",
        f"@{proprietaire}, voici les découvertes de la semaine :",
        "",
    ]
    for fiche in data["decouvertes"]:
        album = (fiche.get("album") or {}).get("nom")
        ligne = f"- **{fiche['nom']}**"
        if album:
            ligne += f" : pour commencer, *{album}*"
        lignes.append(ligne)
    lignes += ["", f"Page de la semaine : {SITE_URL}/semaines/{slug}.html"]
    return "\n".join(lignes)


if __name__ == "__main__":
    slug, data = latest_week()
    print(build_message(slug, data))