---
name: brand-kit-single-source-of-truth
description: |
  Use when building or auditing a complete usable brand kit (logo variants, palette, typography, tone, spacing, do/don't) that must feed a website, app, ads and social posts from one token file. Not for generating a decorative brand-board image only (use brandkit), not for inventing a logo from scratch without brief (use logo-design), not for brand strategy/positioning.
---

# Brand Kit — Source unique de vérité

Use when building or auditing a complete usable brand kit (logo variants, palette, typography, tone, spacing, do/don't) that must feed a website, app, ads and social posts from one token file.

Not for generating a decorative brand-board image only (use brandkit), not for inventing a logo from scratch without brief (use logo-design), not for brand strategy/positioning.

## Principe
Un brand kit utile n'est pas une planche jolie : c'est un **contrat machine-lisible** dont dérivent site, app, pubs et affiches. Toute valeur visuelle existe une seule fois, dans `brand/tokens.json`, puis est projetée en CSS variables, Tailwind theme, variables Figma/Canva et constantes du builder vidéo.

## Livrables obligatoires
| Bloc | Contenu minimal |
|---|---|
| Logo | primaire, horizontal, empilé, icône seule, mono noir, mono blanc, version fond photo |
| Palette | primary, secondary, accent, neutres, succès/alerte/erreur, paires texte/fond validées contraste |
| Typographie | display, texte, chiffres/prix ; graisses, échelle, interlignage |
| Formes | radius, bordures, ombres, glassmorphism (blanc givré seulement si demandé) |
| Ton | 3 adjectifs, exemples oui/non, formules prix/contact, langue(s) |
| Règles | zone de protection, taille min, interdits (déformer, recolorer, filigrane, ombre portée sauvage) |

## tokens.json (schéma)
```json
{"brand":{"name":"","slug":""},"color":{"primary":"#","onPrimary":"#","surface":"#","ink":"#","accent":"#"},
"font":{"display":"Montserrat","body":"Inter","price":"Poppins"},
"radius":{"card":16,"pill":999},"logo":{"clearspace":"0.5x","minWidthPx":96},
"voice":{"adjectives":[],"do":[],"dont":[]}}
```
Générer `tokens.css` (`:root{--brand-primary:…}`) et un `BRAND.md` humain depuis le même JSON — jamais l'inverse, sinon divergence.

## Méthode
1. **Extraire avant d'inventer** : logo réel, couleurs échantillonnées sur les assets réels (sharp/ImageMagick `convert img -format %c histogram:info:`), polices déjà utilisées. Ne jamais remplacer un vrai logo par une imitation.
2. Normaliser : une seule couleur primaire dominante, un accent, neutres chauds ou froids (pas les deux).
3. Valider chaque paire texte/fond ≥ 4.5:1 (≥ 3:1 gros titres) avant de figer la palette.
4. Produire la planche de contrôle (HTML local, fond clair + fond sombre) et la faire valider avant déclinaisons.
5. Versionner : `brand-v1/`, changelog d'une ligne par changement ; les anciens assets restent traçables.

## QA
- [ ] Chaque couleur du site/pub existe dans tokens.json (grep des hex hors tokens = 0)
- [ ] Logo lisible à 96 px et en mono une couleur
- [ ] Aucun prix, contact ou slogan inventé dans les exemples du kit
- [ ] Aucun filigrane sur les exports ; marques tierces jamais imitées ni usurpées

## Exemple d'application
Boulangerie locale : logo rouge existant échantillonné, primaire dérivée, Montserrat titres + Inter texte, prix en Poppins tabulaire ; site, affiches et stories lisent les mêmes tokens.

## En cas de blocage
Si le logo source est un PNG basse résolution, le kit le signale comme dette et limite les usages print jusqu'à obtention du master — on ne vectorise pas approximativement.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Tokens.json validé et versionné
2. [ ] Planche clair/sombre approuvée
3. [ ] Paires de contraste consignées
4. [ ] Exemples de ton oui/non relus
5. [ ] Interdits logo illustrés
6. [ ] Changelog initialisé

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
