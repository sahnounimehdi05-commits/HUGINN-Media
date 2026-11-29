# Outils de fabrication du HUGINN Daily Brief

Ce dossier n'est pas publié (Netlify ne publie que `site/`). Il contient tout ce qu'il faut
pour produire une édition sans dépendre d'un autre espace de stockage.

- `huginn_tpl.py` : gabarit reportlab (couverture, pages à deux colonnes, tableaux,
  encadrés « La lecture de HUGINN », page des sources avec liens cliquables).
- `assets/` : polices intégrées (HuginnLF = Cormorant Garamond à chiffres alignés,
  Newsreader 9 pt, Spectral ; licence SIL OFL) et logo officiel du corbeau
  (`raven_black.png`, `raven_white.png`) extrait des éditions publiées. Ne jamais redessiner le logo.
- `editions/edition_AAAA-MM-JJ.py` : le contenu d'une édition. Pour une nouvelle édition, copier
  le fichier de la veille, remplacer tout le contenu (faits, sources, numéros) puis lancer :

```
python3 tools/editions/edition_AAAA-MM-JJ.py /mnt/user-data/outputs/HUGINN_DAILY_BRIEF_AAAA-MM-JJ.pdf
```

Le gabarit lève une erreur si un bloc déborde de sa page : raccourcir le texte plutôt que
réduire les corps. Contrôles avant publication : `pdftoppm` (relecture visuelle de chaque page),
`pdffonts` (toutes les polices intégrées), nombre de pages entre 8 et 12.

Publication : `python3 scripts/publish_edition.py --pdf … --title "…" --refs N`, puis commit et push sur `main`.
