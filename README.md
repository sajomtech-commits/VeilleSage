# VeilleSage

Page mobile qui regroupe toutes les veilles de Rachid : IA, agents, outils,
mobile, sécurité, design, web, data… avec les audios du matin (Spotify)
dans un lecteur collé en bas de l'écran, comme Spotify.

**Page publique :** https://sajomtech-commits.github.io/VeilleSage/

## Ce qu'il y a dedans

- `index.html` — la page, pensée mobile d'abord : navigation en bas
  (Aujourd'hui / IA / GitHub / Audio / Favoris), recherche, filtres par
  catégorie, favoris gardés dans le navigateur (localStorage).
- `actu.json` — les données affichées (dépôts GitHub récents et populaires,
  descriptions telles que fournies par GitHub).
- `scripts/update_veille.py` — régénère `actu.json` via l'API GitHub Search.
- `.github/workflows/update-veille.yml` — lance la mise à jour chaque matin
  vers 7 h (heure de Paris) et commit seulement si les données changent.

## Audios

- Veille Tech / IA avec Jarvis : https://open.spotify.com/show/7nmUmJ0LD1RWZ4MFDONU7O
- Veille GitHub avec Jarvis : https://open.spotify.com/show/2LUkRurDX86JX7XLwgxGay

## Mise à jour automatique

GitHub Actions exécute le script avec le jeton intégré du workflow
(`GITHUB_TOKEN`, fourni par GitHub, jamais écrit dans le code).
On peut aussi lancer la mise à jour à la main depuis l'onglet
**Actions → Mise à jour VeilleSage → Run workflow**.

## Sécurité

Ne jamais mettre de jeton, mot de passe ou clé dans le code, même découpé
en morceaux : ce dépôt est public, tout ce qui y est écrit est visible par
tout le monde, y compris dans l'historique. Les secrets passent uniquement
par les variables d'environnement / secrets GitHub Actions.
