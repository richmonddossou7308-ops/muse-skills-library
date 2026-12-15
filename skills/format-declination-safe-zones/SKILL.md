---
name: format-declination-safe-zones
description: |
  Use when recomposing one campaign visual into 9:16, 1:1, 4:5 and 16:9 with platform safe zones so logo, price, face and CTA are never covered by app interface or cropped. Not for generic image resizing/cropping only (use 50-asset-resize-global), not for video editing timelines, not for print posters.
---

# Déclinaisons formats — safe zones 9:16/1:1/16:9

Use when recomposing one campaign visual into 9:16, 1:1, 4:5 and 16:9 with platform safe zones so logo, price, face and CTA are never covered by app interface or cropped.

Not for generic image resizing/cropping only (use 50-asset-resize-global), not for video editing timelines, not for print posters.

## Safe zones de référence (1080 de large)
| Format | Taille | Zones à éviter |
|---|---|---|
| 9:16 story/Reels/TikTok | 1080×1920 | haut ~250 px (profil), bas ~420 px (légende/CTA), droite ~140 px (actions) |
| 4:5 fil portrait | 1080×1350 | bords 60 px |
| 1:1 carré | 1080×1080 | bords 60 px, miniature grille centrée |
| 16:9 paysage | 1920×1080 | bas ~120 px (barre lecteur), coins |

Vérifier les zones sur la plateforme cible du moment : elles évoluent ; en cas de doute, garder le contenu essentiel dans les 80 % centraux.

## Méthode de recomposition
1. Identifier les éléments intouchables : visage/produit, prix, logo, CTA. Ils vivent dans la zone sûre de **chaque** format.
2. Recomposer par format : déplacer/agrandir le sujet, fond étendu par la couleur du kit ou photo floutée assumée — jamais étirer le sujet.
3. Garder la même hiérarchie et les mêmes rôles couleur ; seul l'agencement change.
4. Superposer un calque de contrôle safe-zone par format et inspecter avant export ; exporter sans le calque.
5. Vidéo 720p : mêmes zones à 720×1280 (diviser par 1,5), sous-titres au-dessus de la zone basse.

## Pièges
- Prix ou téléphone dans le bas 9:16 = masqué par la légende.
- Logo en coin haut droit recouvert par les icônes d'action.
- Recadrage automatique plateforme qui coupe les bords : marge 5 % partout.

## QA
- [ ] Calque safe-zone vérifié sur chaque format
- [ ] Éléments intouchables visibles dans l'aperçu plateforme réel
- [ ] Aucun étirement, hiérarchie identique partout

## Exemple d'application
Visuel campagne décliné story (prix au centre, hors zone basse), carré grille, 16:9 miniature ; calques de contrôle vérifiés format par format.

## En cas de blocage
Si le sujet remplit tout le cadre, fond de marque étendu et sujet réduit plutôt que prix ou logo dans une zone masquée.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Calques safe-zone vérifiés
2. [ ] Éléments intouchables en zone sûre
3. [ ] Aucun étirement du sujet
4. [ ] Hiérarchie constante
5. [ ] Aperçu plateforme réel contrôlé
6. [ ] Exports nommés par format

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
