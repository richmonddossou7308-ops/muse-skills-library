---
name: product-photo-ecommerce-cleanup
description: |
  Use when cleaning real product photos for a shop/catalogue: background removal or white background, consistent framing, soft shadow, colour fidelity and batch export — without altering the product itself. Not for generating a fake product render, not for lifestyle scene compositing that misrepresents the item, not for video product shots.
---

# Photo produit e-commerce — nettoyage fidèle

Use when cleaning real product photos for a shop/catalogue: background removal or white background, consistent framing, soft shadow, colour fidelity and batch export — without altering the product itself.

Not for generating a fake product render, not for lifestyle scene compositing that misrepresents the item, not for video product shots.

## Règle d'or
Le produit reste **exactement** le vrai produit : forme, couleur, étiquette, prix associé jamais inventés ni « embellis » au point de tromper. Nettoyer le fond oui, transformer l'article non.

## Pipeline unitaire
1. Partir de la photo la plus nette ; si floue/sombre, demander une reprise plutôt que sur-traiter (Real-ESRGAN seulement en secours, vérifier qu'il n'invente pas de détails d'étiquette).
2. Détourage rembg (modèle isnet/u2net) → PNG transparent ; inspecter les bords à 200 % (halos, anses, transparences verre).
3. Fond catalogue : blanc pur ou surface du brand kit, produit occupant 80–85 % du cadre, centré optiquement, marge égale sur toute la série.
4. Ombre de contact douce sous le produit (ellipse floue 15–25 % opacité) — jamais d'ombre portée dramatique qui décolle l'objet.
5. Couleur : balance des blancs neutre, saturation fidèle ; comparer à l'original côte à côte.
6. Export : carré 1600×1600 master, déclinaisons 800/400 WebP, nom `produit-{slug}-{vue}.webp`.

## Cohérence de série
Même fond, même échelle relative (un petit article ne doit pas paraître géant : garder une référence d'échelle ou l'indiquer), même angle dominant, même marge. Traiter en lot avec les mêmes paramètres sharp/rembg, puis contrôle visuel planche-contact de toute la série.

## Pièges
- Détourage qui mange les parties claires sur fond clair : vérifier sur fond sombre de contrôle.
- Reflets/étiquettes illisibles après compression : qualité ≥ 82 sur les packshots.
- Aucun filigrane ajouté ; ne pas retirer un filigrane tiers pour réutiliser l'image d'autrui.

## QA
- [ ] Bords propres à 200 %, aucun halo
- [ ] Couleur fidèle vs original, étiquette lisible
- [ ] Série homogène en planche-contact, poids ≤ 200 Ko en 800 px

## Exemple d'application
Série de 8 produits : détourage rembg, fond crème du kit, marge 12 % constante, ombre de contact, exports 1600/800/400 WebP, planche-contact validée.

## En cas de blocage
Si le détourage mange un produit clair, fond de contraste du kit ou reprise photo sur fond opposé ; ne jamais repeindre le produit.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Détourage inspecté à 200 %
2. [ ] Fond et marge constants
3. [ ] Ombre de contact homogène
4. [ ] Couleur fidèle à l'original
5. [ ] Planche-contact de série validée
6. [ ] Exports 1600/800/400 nommés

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
