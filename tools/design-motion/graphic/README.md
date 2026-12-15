# Design graphique / vectoriel — installé 2026-12-12
Dossier exclusif graphic/ ; preuves ../proofs-graphic/. Aucun sudo, aucun compte, aucun filigrane.
PATH à ajouter: ~/workspace/tools/design-motion/graphic/bin

| Outil | Version | Licence | Source officielle | Taille |
|---|---|---|---|---|
| resvg (+usvg) | 0.51.0 | Apache-2.0 | github.com/linebender/resvg releases | bin 4.3M / 3.1M |
| vtracer | 1.0.0 | MIT | github.com/visioncortex/vtracer releases (musl x86_64) | bin 3.2M |
| potrace (+mkbitmap) | 1.16 | GPL-2+ | Ubuntu noble universe .deb extraits sans sudo (dpkg-deb -x) | root 228K |
| ImageMagick magick | 7.1.2-37 Q16-HDRI | ImageMagick License (permissive, attribution) | github.com/ImageMagick/ImageMagick releases portable linux-x64 | extrait 42M |
| Inkscape | 1.4.4 (dcaf3e7) | GPL (inkscape.org/about/license) | media.inkscape.org AppImage officielle 120236536 o, --appimage-extract (pas de /dev/fuse) | AppImage 115M, extrait 428M |

SHA256 downloads/: resvg e2a3e1fd663fe4d1bb9569b8080dd86115194a47cdf3462c98bdcb2f1c453bb8 ;
usvg 8a0e61fb109b12c0599630b2ae1e8f64ec6236aabb66a9829cc38a48458bf30f ;
vtracer 813381aa7daeb0423033145f8b8f95e730334fe3857bacdc338167e3af9cd4f8 ;
ImageMagick db19d840e1d3513103ff076ba84be48cfdabc46555489b46e62155a0425421c1 ;
Inkscape d217fe05c92faaed5c3af46856b6299c98933dc722819cb5bc2ca052c5522166

## Commandes prouvées
- bin/resvg -w 720 -h 1280 in.svg out.png   (1.3 s, affiche dégradés/texte/flou -> 720x1280 RGBA 199K)
- bin/vtracer --input logo.png --output logo.svg   (400x400 -> SVG 2.6K, re-rendu resvg OK)
- bin/potrace logo.pbm -s -o logo.svg   (wrapper LD_LIBRARY_PATH; SVG 874 o)
- bin/magick in.png -resize 360x640 out.png ; bin/magick fond.png \( logo.png -resize 200x200 \) -gravity southeast -composite out.png
- bin/inkscape in.svg --export-type=png --export-filename=out.png --export-width=720 --export-height=1280
  (headless OK malgré warnings Gtk/Pango sans display; ~12.6 s/export, préférer resvg pour les rendus en série)

## Différés (voir rapport)
GIMP / Krita / Scribus: GUI lourds, AppImages officielles ~234 / ~364 / ~133 Mo,
voie apt bloquée (conflit libpoppler134 +hatch3), headless marginal vs resvg+magick+Inkscape déjà couverts.
