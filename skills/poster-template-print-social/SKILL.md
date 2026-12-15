---
name: poster-template-print-social
description: |
  Use when building a reusable poster template that exports both print-ready A4/A3 (CMYK-aware, bleed, margins) and social formats (story, square) from the same layout system. Not for one-off event flyer copywriting, not for ad banner matrices, not for video posters/thumbnails.
---

# Affiche — template print + social

Use when building a reusable poster template that exports both print-ready A4/A3 (CMYK-aware, bleed, margins) and social formats (story, square) from the same layout system.

Not for one-off event flyer copywriting, not for ad banner matrices, not for video posters/thumbnails.

## Un système, deux sorties
Même grille, mêmes tokens : titre display, visuel réel dominant, infos pratiques (date, lieu, prix, contact exacts), logo, pied de page. Le template est paramétré (texte/photo/prix) pour régénérer sans redessiner.

## Print (A4 210×297 mm, A3)
- Fond perdu 3 mm, marges de sécurité 10 mm, résolution images ≥ 300 dpi à taille réelle (2480×3508 px A4).
- Couleurs : convertir en CMJN pour l'imprimeur si demandé, sinon RVB haute qualité en le signalant ; les couleurs vives d'écran ternissent en print — épreuver.
- Texte corps ≥ 11 pt, infos pratiques ≥ 14 pt ; PDF print (polices embarquées) + PNG de contrôle.
- QR code éventuel : taille ≥ 25 mm, contraste noir/blanc, testé imprimé ou à l'écran avant envoi.

## Social (story 1080×1920, carré 1080×1080)
- Recomposer, pas réduire l'A4 : titre plus gros, infos réduites à l'essentiel, safe zones story respectées.
- Lisible en miniature et en 2 secondes de scroll ; contact en gros, cliquable via le lien de la publication (pas seulement dans l'image).

## Règles
- Dates, lieux, prix, téléphones : exacts et fournis, relus caractère par caractère ; jamais inventés pour « remplir ».
- Photo réelle de l'événement/produit ; pas de visuel trompeur.
- Aucun filigrane ; logos partenaires seulement avec accord et fichiers officiels.

## QA
- [ ] PDF print : fond perdu, polices embarquées, 300 dpi vérifiés
- [ ] Story/carré : rien dans les zones d'interface, lisible en miniature
- [ ] Relecture infos pratiques vs source, QR testé

## Exemple d'application
Affiche événement : A4 print fond perdu + story 1080×1920 recomposée, date/lieu/prix exacts relus, QR testé.

## En cas de blocage
Si l'imprimeur exige du CMJN, convertir et épreuver les couleurs vives ; sinon livrer RVB en le signalant explicitement.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Fond perdu et marges print
2. [ ] 300 dpi et polices embarquées
3. [ ] Infos pratiques relues vs source
4. [ ] Story/carré recomposés
5. [ ] QR testé si présent
6. [ ] PDF + PNG de contrôle livrés

## Paramètres à confirmer avant production
- Source exacte des visuels (photo réelle, master logo, tokens) et droits d'usage.
- Formats et plateformes cibles, avec leurs limites de poids et safe zones du moment.
- Textes, prix et contacts exacts fournis par le client — jamais complétés par invention.
- Validation attendue : qui approuve, sur quelle planche de contrôle, avant quels exports.
- Version du brand kit utilisée, pour régénérer à l'identique si un écart est trouvé.

## Notes de production
- Travailler depuis les masters et les tokens, jamais depuis un export compressé ou une capture d'écran.
- Garder une planche de contrôle à jour : c'est elle qui est validée, pas un fichier isolé.
- Consigner les mesures (contraste, poids, dimensions) dans le livrable pour prouver la QA.
- En cas d'écart trouvé après livraison, corriger la source puis régénérer toutes les déclinaisons touchées.
- Archiver la version précédente avant remplacement ; ne jamais écraser la seule copie validée.
- Signaler explicitement toute limite (source basse résolution, droit manquant, format imposé) plutôt que la masquer.
