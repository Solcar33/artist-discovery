# Artist Discovery

Chaque semaine, ce projet me propose **trois artistes à découvrir** à partir de mon historique d'écoute Spotify, et publie une page de type blog : présentation, nombre de fans, un album pour commencer et des liens d'écoute.

Site : https://solcar33.github.io/artist-discovery/

> Projet d'apprentissage. Je le construis étape par étape et je note chaque étape dans [`notes.md`](notes.md).

## Comment ça marche

1. Mon historique Spotify est résumé en un **profil** : mes 50 artistes les plus écoutés et la liste des artistes que je connais déjà.
2. Pour chacun de ces favoris, **Deezer** donne des artistes associés. Le score d'un candidat dépend de sa position dans la liste et du nombre de fois où j'ai écouté le favori.
3. Trois artistes sont tirés parmi les meilleurs candidats, avec des styles différents. Le tirage est fixé par la semaine, les artistes déjà présentés sont exclus, et une semaine déjà publiée n'est jamais régénérée.
4. Chaque fiche est complétée avec **Deezer** (fans, album, lien d'écoute), **MusicBrainz** (genres, liens) et **Wikipedia** (présentation).
5. Les fiches sont enregistrées en JSON (`content/`), puis transformées en pages HTML avec **Jinja2** (`docs/`).
6. **GitHub Actions** relance tout chaque lundi, **GitHub Pages** publie le site, et une issue GitHub m'annonce les nouveaux artistes.

## Structure du projet

```
src/               code Python : profil, appels aux API, fiches, génération du site
templates/         modèles HTML (Jinja2)
static/            feuille de style CSS
content/           une fiche JSON par semaine
docs/              site généré, publié par GitHub Pages
scripts/           note.sh, pour tenir le journal d'apprentissage
.github/workflows/ le workflow hebdomadaire
notes.md           journal d'apprentissage
```

## Confidentialité

Mon historique Spotify n'est pas dans le dépôt : le dossier `data/` est ignoré par Git. Le workflow lit mon profil d'écoute dans un **secret GitHub** (`SPOTIFY_PROFILE_B64`). Les API utilisées (Deezer, MusicBrainz, Wikipedia) ne demandent aucune clé.

## Lancer le projet chez soi

Il faut Python et un export de ses données Spotify placé dans `data/`.

```bash
python -m venv .venv
source .venv/Scripts/activate          # Windows (Git Bash)
python -m pip install -r requirements.txt
python src/fiche.py                    # génère la semaine dans content/ (--force pour régénérer)
python src/build_site.py               # construit le site dans docs/
```

Pour préparer le profil du workflow : `python src/profil.py` écrit `data/profile.b64`, à copier dans le secret GitHub.

## Limites connues

- Les chiffres affichés sont les **fans Deezer** : ce ne sont pas les « auditeurs mensuels » de Spotify.
- Le profil du workflow est un instantané de mes écoutes, à ré-exporter de temps en temps.
- Deezer donne un ordre d'artistes associés, pas un score : la similarité est approximative.
- Les artistes peu connus ont souvent des informations manquantes (genres, présentation).
- Comparer des noms rate certains alias : une petite liste (`A_IGNORER`) corrige les cas connus.

## Historique

Les semaines 47 à 49 ont été générées avec l'API de Last.fm, dont l'accès est devenu réservé aux abonnés Pro en décembre 2026. Depuis la semaine 50, le projet utilise Deezer et MusicBrainz.

## Sources et crédits

- [Deezer](https://www.deezer.com) : artistes associés, fans, albums, liens d'écoute.
- [MusicBrainz](https://musicbrainz.org) : genres et liens de référence.
- [Wikipedia](https://www.wikipedia.org), via [Wikidata](https://www.wikidata.org) : présentations, sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- [Last.fm](https://www.last.fm) : données des semaines 47 à 49.

## Suite

Ajouter de l'IA pour rédiger la présentation et expliquer pourquoi chaque artiste m'est proposé.