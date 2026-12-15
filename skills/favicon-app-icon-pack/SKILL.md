---
name: favicon-app-icon-pack
description: |
  Use when generating the full favicon/app-icon pack from the brand icon: ico, PNG sizes, maskable PWA icons, apple-touch-icon, manifest entries and browser theme-color. Not for designing the logo/icon itself (use logo-variant-pack-generator), not for native store listing screenshots.
---

# Favicon & app icons — pack complet

Use when generating the full favicon/app-icon pack from the brand icon: ico, PNG sizes, maskable PWA icons, apple-touch-icon, manifest entries and browser theme-color.

Not for designing the logo/icon itself (use logo-variant-pack-generator), not for native store listing screenshots.

## Tailles à produire
| Fichier | Taille | Usage |
|---|---|---|
| favicon.ico | 16/32/48 multi | navigateurs anciens |
| favicon-16/32.png | 16, 32 | onglets |
| apple-touch-icon.png | 180×180 | iOS écran d'accueil (fond plein, pas de transparence) |
| icon-192/512.png | 192, 512 | PWA/Android |
| icon-maskable-512.png | 512 | zone sûre centrale 80 % (cercle) |
| og fallback / tuile | 512 | partages et raccourcis |

## Méthode
1. Partir de l'**icône seule** du kit, simplifiée si le détail meurt à 16 px (version favicon dédiée : symbole plus gras, moins d'éléments).
2. Fond : couleur primaire ou surface du kit, pleine page pour apple/maskable ; transparence seulement pour favicon classique si le symbole tient seul.
3. Maskable : sujet dans le cercle central de 80 % (410 px sur 512), fond débordant jusqu'aux bords — tester avec un masque cercle/squircle.
4. Générer via sharp (resize + fond) depuis un master 1024×1024 ; .ico assemblé depuis les PNG.
5. Brancher : `<link rel=icon>`, `apple-touch-icon`, `manifest.webmanifest` (icons + purpose any/maskable), `<meta name=theme-color>` = primaire du kit.

## Pièges
- Logo horizontal complet en favicon = illisible : toujours l'icône seule.
- Transparence sur apple-touch-icon → fond noir imposé par iOS.
- Sujet collé aux bords masqué par le cercle Android.

## QA
- [ ] Favicon reconnaissable à 16 px dans un vrai onglet
- [ ] Maskable testé sous masque cercle et squircle
- [ ] Manifest valide, theme-color cohérent avec le kit

## Exemple d'application
Icône cœur/symbole de la marque sur fond primaire : favicon 16 px reconnaissable, maskable 512 testé en cercle, theme-color aligné.

## En cas de blocage
Si le symbole est trop détaillé à 16 px, version favicon simplifiée et plus grasse, documentée dans le kit.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Icône seule simplifiée si besoin
2. [ ] Tailles ico/png/apple/maskable
3. [ ] Zone sûre maskable testée
4. [ ] Manifest valide
5. [ ] Theme-color aligné
6. [ ] Favicon vu dans un vrai onglet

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
