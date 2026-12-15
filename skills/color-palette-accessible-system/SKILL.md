---
name: color-palette-accessible-system
description: |
  Use when building a brand color system with WCAG-checked text/background pairs, semantic tokens (surface, ink, accent, states) and dark-mode counterparts exported as CSS variables. Not for picking a decorative palette moodboard only (use color-palette-brief), not for full brand identity (use brand-kit-single-source-of-truth).
---

# Palette accessible — système de couleurs validé

Use when building a brand color system with WCAG-checked text/background pairs, semantic tokens (surface, ink, accent, states) and dark-mode counterparts exported as CSS variables.

Not for picking a decorative palette moodboard only (use color-palette-brief), not for full brand identity (use brand-kit-single-source-of-truth).

## Structure
Une palette de production = rôles, pas une rangée de jolies couleurs :
`primary / on-primary`, `secondary / on-secondary`, `accent`, `surface`, `surface-muted`, `ink`, `muted`, `border`, `success`, `warning`, `error`, plus équivalents dark mode. Chaque rôle a une valeur hex unique dans les tokens du brand kit.

## Méthode
1. Partir des couleurs réelles (logo, produit, boutique) échantillonnées, pas d'une palette générique.
2. Dériver les nuances par luminosité HSL/OKLCH en gardant la teinte : échelle 50→900 pour la primaire seulement ; les autres rôles restent ponctuels.
3. **Valider les paires**, pas les couleurs isolées : texte normal ≥ 4.5:1, gros titre/UI ≥ 3:1, texte sur photo mesuré sur la zone réelle la plus claire.
4. Prix et CTA : couleur d'accent réservée à l'action ; si tout est accent, rien ne ressort.
5. Dark mode : ne pas inverser bêtement — surfaces gris très sombre teinté de la primaire, primaire éclaircie jusqu'à repasser le contraste.

## Contraste (calcul)
Ratio = (L1+0,05)/(L2+0,05), L = luminance relative sRGB. Vérifier par script local (python, formule WCAG) chaque paire déclarée et consigner le tableau dans le kit : paire, ratio, verdict. Une paire qui échoue ne part pas en production, on ajuste la luminosité, jamais on ne « fait avec ».

## Export
```css
:root{--color-primary:#;--color-on-primary:#;--color-surface:#;--color-ink:#;--color-accent:#}
@media (prefers-color-scheme:dark){:root{--color-surface:#;--color-ink:#}}
```
Mêmes valeurs projetées dans le builder vidéo/affiches : un hex modifié = tokens + régénération, jamais retouche locale.

## QA
- [ ] Tableau des paires avec ratios ≥ seuils, joint au kit
- [ ] Daltonisme : l'information ne repose jamais sur la seule couleur (icône/texte en plus)
- [ ] Aucune couleur hors tokens dans les livrables (grep hex)

## Exemple d'application
Primaire rouge boulangerie : texte blanc dessus mesuré, accent doré réservé aux prix/CTA, surface crème chaude, ink brun-noir ; dark mode dérivé et re-mesuré.

## En cas de blocage
Si la couleur de marque échoue au contraste en texte, elle reste en fond/grand titre et une nuance assombrie sert au texte — jamais l'inverse.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Rôles sémantiques complets
2. [ ] Tableau des ratios joint
3. [ ] Dark mode re-mesuré
4. [ ] Accent réservé à l'action
5. [ ] Grep hex hors tokens = 0
6. [ ] Test daltonisme effectué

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
