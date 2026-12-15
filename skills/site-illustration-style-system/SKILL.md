---
name: site-illustration-style-system
description: |
  Use when defining and producing a consistent illustration style for a website/app (empty states, onboarding, sections): palette-locked flat shapes, character/scene rules and SVG delivery. Not for product photography, not for logo/icon sets, not for copying a named illustrator's style or a stock library's artwork.
---

# Illustrations site — système de style

Use when defining and producing a consistent illustration style for a website/app (empty states, onboarding, sections): palette-locked flat shapes, character/scene rules and SVG delivery.

Not for product photography, not for logo/icon sets, not for copying a named illustrator's style or a stock library's artwork.

## Définir le style une fois
| Axe | Décision à figer |
|---|---|
| Palette | uniquement les tokens du brand kit + 2 neutres |
| Formes | géométriques douces, radius du kit, pas de contours noirs sauf choix assumé |
| Personnages | proportions, diversité locale réelle, tenues du contexte, jamais de clichés |
| Ombres | plates décalées ou aucune ; jamais de dégradés photo |
| Composition | un sujet, beaucoup d'air, fond surface du kit |
| Format | SVG vectoriel prioritaire, PNG @2x en secours |

## Production
Dessiner en SVG (Inkscape/code) ou générer puis **recolorer aux tokens** et simplifier — une illustration générée aux couleurs hors kit casse la cohérence. Séries : même grille de cadrage (ex. 800×600), même échelle de personnages d'une scène à l'autre, réutiliser les éléments (boutique, téléphone, panier) comme bibliothèque de composants SVG.

## Usages types
États vides (panier vide, aucun résultat), onboarding 3 écrans, sections « comment ça marche », page 404. Chaque illustration sert un message ; décoratif pur = à supprimer (poids et bruit).

## Accessibilité et poids
Alt vide si décorative, descriptif si informative. SVG optimisé (paths simplifiés, pas de raster embarqué), cible ≤ 60 Ko par illustration ; lazy-load sous la ligne de flottaison.

## Pièges
- Mélanger styles (flat + 3D + photo détourée) dans la même page.
- Personnages incohérents d'un écran à l'autre (visage/tenue qui changent).
- Imiter le style signature d'un illustrateur ou d'une marque connue.

## QA
- [ ] Planche de la série : palette, formes, personnages cohérents
- [ ] Zéro couleur hors tokens, SVG léger
- [ ] Lisible et propre à 320 px de large

## Exemple d'application
« Comment commander » en 3 scènes SVG aux couleurs du kit : choisir, commander par message, livraison — mêmes personnages, même cadrage.

## En cas de blocage
Si le délai ne permet pas du sur-mesure, illustrations géométriques simples aux tokens plutôt qu'une banque d'images hors style.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Style figé dans le kit
2. [ ] Palette limitée aux tokens
3. [ ] Personnages cohérents en série
4. [ ] SVG optimisés et légers
5. [ ] Alt décidé par illustration
6. [ ] Lisible à 320 px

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
