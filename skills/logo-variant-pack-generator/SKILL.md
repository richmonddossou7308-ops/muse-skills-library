---
name: logo-variant-pack-generator
description: |
  Use when deriving a complete logo variant pack (horizontal, stacked, icon-only, mono, reversed, favicon-safe) from one approved master logo with clearspace and minimum sizes. Not for designing a new logo concept (use logo-design/logo-designer), not for animating a logo (use logo-animation), not for tracing a third-party trademark to imitate it.
---

# Logo — Pack de variantes propres

Use when deriving a complete logo variant pack (horizontal, stacked, icon-only, mono, reversed, favicon-safe) from one approved master logo with clearspace and minimum sizes.

Not for designing a new logo concept (use logo-design/logo-designer), not for animating a logo (use logo-animation), not for tracing a third-party trademark to imitate it.

## Entrée
Un seul master approuvé, idéalement SVG. Si seul un PNG existe : détourer (rembg si fond uni), vectoriser avec vtracer/Inkscape seulement si le tracé reste fidèle — comparer côte à côte à 400 %, rejeter tout tracé qui déforme lettres ou symbole. Un vrai logo client ne se « redessine » jamais approximativement.

## Variantes à produire
| Variante | Usage | Règle |
|---|---|---|
| Primaire horizontale | en-tête site, affiches | symbole + nom sur une ligne |
| Empilée | carré, réseaux, packaging | symbole au-dessus du nom |
| Icône seule | favicon, avatar, app | symbole recentré optiquement, pas géométriquement |
| Mono noir / mono blanc | tampon, gravure, fond photo | une seule encre, aucun dégradé |
| Inversée couleur | fond primaire sombre | contraste vérifié, pas de halo |
| Texte seul | pied de page, mentions | typographie du kit, crénage figé |

## Règles de construction
- **Zone de protection** = hauteur du symbole × 0,5 tout autour ; rien n'y entre, ni texte ni bord de carte.
- **Taille minimale** : horizontale ≥ 96 px écran / 25 mm print ; icône ≥ 16 px testée en favicon réel.
- Fond transparent par défaut (PNG/SVG), jamais de fond blanc « collé » sauf variante explicitement sur fond.
- Exporter SVG (resvg pour contrôle rendu), PNG @1x/@2x/@3x via sharp, PDF print si affiche.
- Nommage : `logo-{variante}-{couleur}-{taille}.svg|png` (voir skill manifeste d'assets).

## Pièges
- Recadrer au ras du symbole casse l'équilibre optique : garder la marge de protection dans le fichier icône.
- Le mono blanc sur photo claire disparaît : prévoir voile sombre ou version couleur, tester sur la photo réelle.
- Ne jamais étirer pour « remplir » un format : letterbox ou variante empilée.
- Aucun filigrane, aucune marque tierce reproduite sans droit.

## Exemple d'application
Logo horizontal pour l'en-tête du site, icône seule pour l'avatar WhatsApp/Facebook, mono blanc sur les photos produits, empilée pour les affiches carrées.

## En cas de blocage
Si le symbole seul n'est pas reconnaissable, créer une version icône simplifiée validée par le client plutôt que réduire le logo complet.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Master source identifié et archivé
2. [ ] Variantes exportées SVG+PNG
3. [ ] Zone de protection respectée
4. [ ] Test 16 px et mono effectués
5. [ ] Fonds transparents vérifiés
6. [ ] Nommage conforme au manifeste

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
