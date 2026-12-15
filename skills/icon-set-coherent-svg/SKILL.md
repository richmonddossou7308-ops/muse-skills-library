---
name: icon-set-coherent-svg
description: |
  Use when creating or completing a coherent SVG icon set for a site/app: one grid, one stroke weight, rounded caps, optical sizing and currentColor theming from the brand kit. Not for logo design, not for emoji/sticker illustration, not for copying a proprietary icon font's glyphs.
---

# Icônes — set SVG cohérent

Use when creating or completing a coherent SVG icon set for a site/app: one grid, one stroke weight, rounded caps, optical sizing and currentColor theming from the brand kit.

Not for logo design, not for emoji/sticker illustration, not for copying a proprietary icon font's glyphs.

## Système avant dessin
Un set cohérent se définit avant la première icône :
| Paramètre | Valeur type |
|---|---|
| Grille | 24×24, zone de sécurité 2 px |
| Trait | 1,8–2 px, constant à toutes les tailles |
| Terminaisons/jointures | rondes (`stroke-linecap/join:round`) |
| Style | contour OU plein, jamais mélangés sans règle |
| Coins | radius cohérent avec les cartes du kit |
| Couleur | `currentColor`, accent seulement pour l'état actif |

## Méthode
1. Lister les icônes réellement nécessaires (navigation, actions, catégories produits) — pas de set de 200 icônes décoratives.
2. Dessiner en SVG paths simples (Inkscape ou code), formes géométriques de base, métaphores universelles : panier, téléphone, localisation, horloge, WhatsApp-like générique sans copier la marque.
3. Tester à 16/20/24/32 px : si le détail disparaît à 16 px, simplifier.
4. Optimiser : paths nettoyés, `viewBox` unique, aucun raster embarqué, resvg pour contrôle rendu.
5. Livrer sprite SVG (`<symbol>`) + fichiers individuels nommés `icon-{nom}.svg`.

## Accessibilité
Icône seule = `aria-label` sur le bouton ; icône décorative = `aria-hidden=true`. Jamais d'information portée par la seule icône sans texte dans la navigation principale mobile.

## Pièges
- Mélanger des icônes de sources différentes (traits et styles incohérents) : redessiner dans le système.
- Détails fins et doubles contours illisibles en petit.
- Marques tierces (réseaux sociaux) : utiliser leurs glyphes officiels selon leurs règles, ne pas les redessiner approximativement.

## QA
- [ ] Planche du set à 24 px : trait et style uniformes
- [ ] Lisible à 16 px, cible tactile ≥ 44 px
- [ ] currentColor partout, zéro couleur codée en dur

## Exemple d'application
Navigation boutique : accueil, catalogue, panier, commande, contact, localisation — grille 24, trait 2, currentColor, actif en accent.

## En cas de blocage
Si une métaphore n'existe pas dans le set, la dessiner dans le système ; ne pas importer une icône d'un autre style.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Grille et trait uniques
2. [ ] Test 16/24/32 px passé
3. [ ] CurrentColor partout
4. [ ] Sprite et fichiers individuels
5. [ ] Aria-label/aria-hidden posés
6. [ ] Planche du set homogène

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
