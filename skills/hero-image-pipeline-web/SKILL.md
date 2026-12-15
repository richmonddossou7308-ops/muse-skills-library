---
name: hero-image-pipeline-web
description: |
  Use when producing a website/app hero image from a real photo: art-directed crop per breakpoint, overlay contrast for headline text, responsive sizes and fast loading without covering the subject. Not for product packshots on white (use product-photo-ecommerce-cleanup), not for video hero loops (motion skills), not for stock-photo selection alone.
---

# Hero image — pipeline site/app

Use when producing a website/app hero image from a real photo: art-directed crop per breakpoint, overlay contrast for headline text, responsive sizes and fast loading without covering the subject.

Not for product packshots on white (use product-photo-ecommerce-cleanup), not for video hero loops (motion skills), not for stock-photo selection alone.

## Principe
Le hero vend en 2 secondes : sujet réel net, titre lisible, chargement quasi instantané. On part d'une **vraie photo** (boutique, produit, lieu) ; une image générée ne remplace jamais le vrai produit ni le vrai lieu quand ils existent.

## Pipeline
1. **Choisir** la photo où le sujet laisse une zone calme pour le titre (tiers gauche ou bas). Sinon titre sous l'image, jamais par-dessus un visage/produit.
2. **Recadrer par breakpoint**, pas un seul crop étiré : desktop 16:9 (1920×1080), tablette 4:3, mobile 4:5 ou 9:16 court. Point focal déclaré (`object-position`) pour garder le sujet.
3. **Contraste du titre** : voile dégradé (noir 55 %→0) côté texte ou carte glassmorphism blanche si demandée ; mesurer le contraste sur la zone réelle ≥ 4.5:1.
4. **Décliner** avec sharp : largeurs 480/768/1200/1920, WebP + AVIF, qualité ~80, `srcset`+`sizes`, `fetchpriority=high` pour le hero (c'est le LCP), jamais lazy sur le hero.
5. Alt descriptif réel (sujet + lieu), pas « image hero ».

## Commandes type (sharp CLI / node)
```bash
npx sharp -i hero-src.jpg -o hero-1200.webp resize 1200 --format webp --quality 80
```
Ou pipeline node sharp `.resize({width}).webp({quality:80})` en boucle sur les largeurs ; vérifier le poids final (cible mobile ≤ 150 Ko).

## Pièges
- Texte incrusté dans l'image : interdit pour le titre principal (SEO, accessibilité, déclinaisons) — le texte vit en HTML.
- Surexposition « premium » qui lave le produit : garder les couleurs réelles, correction légère seulement.
- Hero vidéo autoplay lourd : si vidéo, poster image obligatoire, 720p max, muet, boucle courte.

## QA
- [ ] LCP mesuré, hero ≤ 150 Ko mobile
- [ ] Titre lisible sur la photo réelle à 360 px
- [ ] Sujet jamais coupé ni couvert par le texte/CTA

## Exemple d'application
Photo réelle de la devanture/produits, crop mobile 4:5 centré sur le produit phare, voile bas pour le titre, AVIF 480 px sous 120 Ko en LCP.

## En cas de blocage
Si la seule photo est sombre ou floue, hero typographique sur surface de marque + photo produit nette en carte, plutôt qu'un fond médiocre plein écran.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Photo réelle choisie et cadrée par breakpoint
2. [ ] Point focal déclaré
3. [ ] Contraste titre mesuré
4. [ ] Srcset AVIF/WebP généré
5. [ ] Fetchpriority sur le hero
6. [ ] Poids mobile sous la cible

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
