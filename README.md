# HUGINN Daily Brief — site

- `site/` : le site publié sur GitHub Pages (https://sahnounimehdi05-commits.github.io/huginn-media/).
- `scripts/publish_edition.py` : ajoute une édition (PDF, couverture, page d’accueil).

Exemple : `python3 scripts/publish_edition.py --pdf HUGINN_DAILY_BRIEF_2026-11-27.pdf --title "…" --refs 35`

GitHub Pages republie le site à chaque push sur `main` (workflow « Déployer le site »). Netlify n'est plus utilisé.
