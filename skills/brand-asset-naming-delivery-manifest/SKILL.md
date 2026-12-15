---
name: brand-asset-naming-delivery-manifest
description: |
  Use when packaging and delivering a brand asset set: naming convention, folder structure by usage, formats/sizes matrix, manifest with checksums and usage notes so anyone can find the right file. Not for creating the assets themselves, not for cloud storage/account setup, not for licensing contracts.
---

# Assets marque — nommage, livraison, manifeste

Use when packaging and delivering a brand asset set: naming convention, folder structure by usage, formats/sizes matrix, manifest with checksums and usage notes so anyone can find the right file.

Not for creating the assets themselves, not for cloud storage/account setup, not for licensing contracts.

## Arborescence de livraison
```
brand-{slug}-v{n}/
  01-logo/        svg + png @1x@2x@3x, variantes
  02-couleurs-typo/ tokens.json, tokens.css, BRAND.md
  03-photos-produits/ master + web
  04-social-og/   og, carré, story
  05-icones-favicon/
  06-affiches-bannieres/
  MANIFEST.md
```

## Nommage
`{type}-{sujet}-{variante}-{taille}.{ext}` en minuscules sans accents ni espaces :
`logo-primaire-couleur.svg`, `produit-pack-noel-800.webp`, `og-accueil-1200x630.jpg`, `banner-promo-1080x1350.png`. Jamais `final2`, `nouveau`, `IMG_1234` dans une livraison.

## MANIFEST.md
Tableau : fichier, usage prévu, dimensions, poids, fond (transparent/plein), source (photo réelle/généré), droits/consentement si personne identifiable. Plus : version, date, changelog, règles rapides (zone de protection, interdits, prix/contacts de référence exacts).

## Intégrité
Checksums SHA-256 des fichiers livrés dans le manifeste ; vérifier après transfert (lien de téléchargement direct fourni quand l'aperçu peut échouer). Conserver les masters (SVG, PNG pleine taille, photos originales) séparés des exports web — on ne régénère jamais depuis un export compressé.

## Règles
- Aucun filigrane sur les livrables ; ne pas livrer d'assets tiers sans droit d'usage.
- Consentement des personnes photographiées noté au manifeste.
- Une seule version « courante » ; les anciennes archivées, pas mélangées.

## QA
- [ ] Chaque fichier du dossier est au manifeste, et inversement
- [ ] Noms conformes à la convention, zéro `final2`
- [ ] Checksums vérifiés, lien de livraison testé

## Exemple d'application
Livraison client : arborescence 01→06, manifeste avec usages et checksums, masters séparés des exports web, lien direct testé.

## En cas de blocage
Si un fichier source manque (master logo, photo originale), le noter au manifeste comme dette plutôt que livrer un export compressé comme master.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Arborescence complète
2. [ ] Nommage sans accents ni espaces
3. [ ] Manifeste exhaustif et inversement
4. [ ] Checksums SHA-256 vérifiés
5. [ ] Masters séparés des exports
6. [ ] Lien de livraison testé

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
