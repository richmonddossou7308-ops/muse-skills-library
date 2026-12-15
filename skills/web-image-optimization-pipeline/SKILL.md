---
name: web-image-optimization-pipeline
description: |
  Use when optimizing a site/app image set for speed: WebP/AVIF conversion, responsive srcset widths, lazy loading rules, compression targets and a before/after weight report with sharp. Not for choosing or art-directing the images, not for video compression, not for CDN/account setup.
---

# Optimisation images web — WebP/AVIF/srcset

Use when optimizing a site/app image set for speed: WebP/AVIF conversion, responsive srcset widths, lazy loading rules, compression targets and a before/after weight report with sharp.

Not for choosing or art-directing the images, not for video compression, not for CDN/account setup.

## Cibles
| Type | Largeurs | Poids cible |
|---|---|---|
| Hero | 480/768/1200/1920 | ≤ 150 Ko mobile |
| Produit | 400/800/1600 | ≤ 200 Ko en 800 |
| Vignette/carte | 320/640 | ≤ 60 Ko |
| Illustration SVG | vectoriel | ≤ 60 Ko |

## Pipeline sharp (local, aucun compte)
1. Inventorier : dimensions, poids, usage réel (affichée à quelle taille CSS ?). Ne jamais servir 2400 px pour un affichage 400 px.
2. Convertir : AVIF qualité ~55–65 + WebP ~78–82 + JPEG secours si besoin ; comparer visuellement les zones critiques (étiquettes, visages, prix incrustés).
3. Générer les largeurs du srcset (×1, ×1.5, ×2 de la taille d'affichage max), jamais d'upscale.
4. Balisage : `<picture>` AVIF→WebP→JPEG, `srcset`+`sizes` honnêtes, `width`/`height` ou `aspect-ratio` pour zéro CLS.
5. Chargement : hero `fetchpriority=high` sans lazy ; tout le reste `loading=lazy` + `decoding=async` ; précharger uniquement le hero.

## Rapport avant/après
Tableau par image : avant (format/px/Ko) → après, % gagné, qualité vérifiée. Total page avant/après. Sans ce rapport, l'optimisation n'est pas prouvée.

## Pièges
- AVIF trop compressé = visages/étiquettes pâteux : contrôle visuel obligatoire.
- Supprimer les métadonnées utiles (orientation EXIF à appliquer avant strip).
- Lazy sur le hero = LCP dégradé.

## QA
- [ ] Aucune image servie > 2× sa taille d'affichage
- [ ] CLS ~0 (dimensions déclarées), LCP hero prioritaire
- [ ] Rapport de poids joint, qualité visuelle validée

## Exemple d'application
Catalogue 40 photos : AVIF/WebP en 400/800, lazy sous le pli, hero prioritaire ; rapport avant/après montrant le gain total de la page.

## En cas de blocage
Si AVIF dégrade les étiquettes, WebP qualité supérieure pour ces images-là ; la fidélité produit prime sur le poids.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Inventaire dimensions/poids fait
2. [ ] AVIF/WebP comparés visuellement
3. [ ] Srcset honnête sans upscale
4. [ ] Dimensions déclarées anti-CLS
5. [ ] Lazy partout sauf hero
6. [ ] Rapport avant/après joint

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
