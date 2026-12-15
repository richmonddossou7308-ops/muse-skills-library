---
name: image-accessibility-alt-contrast-qa
description: |
  Use when auditing images and visual assets for accessibility: meaningful alt text in French, decorative vs informative decision, text-on-image contrast and touch-target checks before publishing. Not for writing SEO keyword-stuffed alt, not for full WCAG site audit (use a11y skills), not for captioning video.
---

# Accessibilité images — alt, contraste, QA

Use when auditing images and visual assets for accessibility: meaningful alt text in French, decorative vs informative decision, text-on-image contrast and touch-target checks before publishing.

Not for writing SEO keyword-stuffed alt, not for full WCAG site audit (use a11y skills), not for captioning video.

## Alt : décider d'abord
| Cas | Alt |
|---|---|
| Produit | « {Produit} {variante} — {détail visible utile} », prix dans le texte, pas seulement l'image |
| Photo lieu/équipe | qui/quoi/où, en une phrase |
| Décorative pure | `alt=""` (vide, pas absent) |
| Logo | nom de la marque |
| Image-lien | destination de l'action |
Interdits : « image de… », bourrage de mots-clés, alt identique copié sur toute une série, informations essentielles uniquement dans l'image.

## Contraste texte sur image
Mesurer sur la zone réelle derrière le texte (pixel le plus clair si texte blanc) : ≥ 4.5:1 texte normal, ≥ 3:1 gros titre. Solutions par ordre : déplacer le texte, voile dégradé, carte pleine/glassmorphism blanche si demandée, changer la couleur du texte. Ne jamais baisser l'opacité du texte pour « l'élégance ».

## Autres contrôles visuels
- Cibles tactiles ≥ 44×44 px, espacement suffisant.
- Information jamais par la seule couleur (état, prix barré : ajouter texte/icône).
- Zoom 200 % sans perte ni débordement ; texte des affiches repris en texte dans la publication.
- Animations/GIF : pas de clignotement > 3/s, pause possible, `prefers-reduced-motion` respecté.

## Livrable
Tableau d'audit : asset, type (info/déco), alt proposé, contraste mesuré, verdict, correction. Appliquer puis re-mesurer — un audit sans re-vérification ne vaut rien.

## QA
- [ ] Chaque image a un alt décidé (vide si décorative)
- [ ] Contrastes mesurés ≥ seuils, valeurs consignées
- [ ] Lecteur d'écran : l'ordre et les alts racontent la page

## Exemple d'application
Audit boutique : alts produits descriptifs, décoratives en alt vide, titre hero re-mesuré sur la photo réelle, corrections appliquées et re-vérifiées.

## En cas de blocage
Si le contraste échoue sur photo, voile ou carte pleine ; jamais texte semi-transparent sur image chargée.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Alt décidé pour chaque image
2. [ ] Contrastes mesurés et consignés
3. [ ] Cibles tactiles ≥ 44 px
4. [ ] Info jamais par la seule couleur
5. [ ] Zoom 200 % sans perte
6. [ ] Corrections re-vérifiées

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
