# VeilleSage

Page mobile élégante qui regroupe les trois veilles de Rachid, en français :
**IA**, **GitHub** et **Réparation téléphone**. Mini-articles rédigés en
français, chaque info sourcée, datée, avec lien vers la source.

**Page publique :** https://sajomtech-commits.github.io/VeilleSage/

## Contenu

- `index.html` — la page, mobile d'abord, design éditorial, 3 onglets,
  bandeau audio Spotify par veille.
- `actu.json` — l'édition du jour : `sections.ia`, `sections.github`,
  `sections.reparation` (articles : titre, resume, source, date, url, tag,
  stars optionnel) et `audios` (liens Spotify par onglet).
- `scripts/update_veille.py` — ancien script de collecte GitHub, sans secret.

## Mise à jour

Chaque matin vers 6 h 45 (heure de Paris), une tâche programmée Muse
recherche les infos récentes des trois veilles, rédige les mini-articles en
français avec sources vérifiées, republie `actu.json` ici et vérifie la page.
Aucun workflow GitHub Actions n'est utilisé.

## Audios

- Veille Tech / IA avec Jarvis : https://open.spotify.com/show/7nmUmJ0LD1RWZ4MFDONU7O
- Veille GitHub avec Jarvis : https://open.spotify.com/show/2LUkRurDX86JX7XLwgxGay

## Sécurité

Ne jamais mettre de jeton, mot de passe ou clé dans le code, même découpé
en morceaux : ce dépôt est public, tout y est visible, y compris dans
l'historique. Les secrets passent uniquement par les variables
d'environnement.
