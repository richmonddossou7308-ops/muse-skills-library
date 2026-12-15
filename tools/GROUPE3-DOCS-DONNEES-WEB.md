# Groupe 3/4 — Docs / Données / Web (installé et testé le 2026-12-12)

Tous les exécutables sont dans `~/workspace/tools/bin/` (ajouter au PATH :
`export PATH="$HOME/workspace/tools/bin:$PATH"`).

| Outil | Version | Emplacement | Source officielle |
|---|---|---|---|
| pandoc | 3.14 | opt/pandoc-3.14 (163 Mo) | github.com/jgm/pandoc releases, pandoc-3.14-linux-amd64.tar.gz |
| duckdb CLI | v2.0.1 | opt/duckdb-2.0.1 (75 Mo) | github.com/duckdb/duckdb releases, duckdb-cli-linux-amd64.tar.gz |
| qpdf | 12.4.3 | opt/qpdf-12.4.3 (11 Mo), sha256 vérifié | github.com/qpdf/qpdf releases, qpdf-12.4.3-bin-linux-x86_64.zip |
| exiftool | 13.68 | opt/Image-ExifTool-13.68 (35 Mo), Perl système | cpan.metacpan.org/authors/id/E/EX/EXIFTOOL/Image-ExifTool-13.68.tar.gz (exiftool.org renvoie 404 sur le tarball) |
| tesseract | 5.3.4, langues fra+eng+osd | opt/apt-root-docs (123 Mo, partagé avec gs) | .deb Ubuntu noble extraits sans sudo (apt-get download + dpkg -x), wrapper bin/tesseract (LD_LIBRARY_PATH + TESSDATA_PREFIX) |
| ghostscript (gs) | 10.02.1 | opt/apt-root-docs (partagé) | idem .deb Ubuntu, wrapper bin/gs (LD_LIBRARY_PATH + GS_LIB + GS_FONTPATH) |
| venv-docs | Python 3.12 | venv-docs (118 Mo) | pip : pikepdf 10.18.4, pypdf 7.3.1, Pillow 13.0.0, WeasyPrint 70.0 |
| sqlite3 | 3.45.1 | /usr/bin/sqlite3 (déjà présent) + module python intégré | système |

## Commandes exactes (registre)
```sh
export PATH="$HOME/workspace/tools/bin:$PATH"
pandoc doc.md -o doc.docx
PATH="$HOME/workspace/tools/venv-docs/bin:$PATH" pandoc doc.md --pdf-engine=weasyprint -o doc.pdf
tesseract image.png stdout -l fra        # ou -l eng, -l fra+eng
exiftool -Artist -ImageDescription photo.jpg
qpdf --check doc.pdf ; qpdf doc.pdf --pages . 1-2 -- extrait.pdf
gs -dBATCH -dNOPAUSE -sDEVICE=png16m -r150 -sOutputFile=page-%d.png doc.pdf
gs -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -sOutputFile=sortie.pdf doc.pdf
duckdb -c "SELECT * FROM 'ventes.csv';"
sqlite3 base.db "SELECT ..."
~/workspace/tools/venv-docs/bin/python -c "import pikepdf, pypdf"
```

## Tests réels passés (fichiers dans tests/)
- pandoc : doc.md → doc.docx (11 Ko), doc.html, doc.pdf via WeasyPrint (9,2 Ko, validé qpdf)
- tesseract fra sur image PIL : « Bonjour Cotonou 2026 / [boulangerie] pain 500 F » exact
- exiftool : écriture + relecture Artist/ImageDescription sur photo.jpg
- qpdf : --check OK, extraction pages 1-2 ; pikepdf : lecture 3 pages + titre
- gs : rendu page PDF → PNG, réécriture pdfwrite 1.4 validée par qpdf
- duckdb : requête SQL agrégée sur ventes.csv ; sqlite3 CLI + module : création/insert/select

## Notes
- Aucun sudo, aucun compte, aucun paiement. Archives de téléchargement supprimées après installation.
- Pas de moteur LaTeX (pdflatex absent) : PDF via WeasyPrint à la place.
- pytesseract non installé : inutile, le binaire tesseract est présent (l'appeler en subprocess).
- Module python duckdb non installé : le CLI suffit (pip install duckdb possible dans venv-docs si besoin).
