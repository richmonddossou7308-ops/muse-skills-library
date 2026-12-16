---
name: styles-motion-design-catalogue-720p
description: Choisir et appliquer un style de motion design codé depuis un catalogue de 15 styles éprouvés (line boil, isométrique 2.5D, flat vector, line art, rendu 3D doux, morphing de formes, sticker explainer, HUD cyberpunk, collage découpé, aurora glassmorphism, Bauhaus géométrique, synthwave VHS, pixel art, liquid motion, captions variété 9:16), film déterministe rendu frame par frame, revue critique en deux passes. Use when [nom] demande un style précis ou hésite entre plusieurs pour une pub, un reel ou un explainer. Not for le motion design générique sans style nommé (hyperframes/remotion), ni les styles OpenMotion déjà catalogués (openmotion-design-styles).
---

# Catalogue de styles motion design, rendu 720p

Méthode originale tirée de l'étude du dépôt MIT Vincentwei1021/mg-styles-15
(lu le 15 déc. 2026 ; code, prompts et films sous MIT, aucun fichier copié :
on réécrit la méthode avec HyperFrames/GSAP/ffmpeg déjà installés ici).

## Les 15 styles et leur usage chez [nom]

1. Frame-by-frame / line boil : fait main, chaleureux, hooks artisanaux.
2. Isométrique 2.5D : ville, boutique, processus qui grandit.
3. Flat vector : pub produit nette, un point focal, prix lisibles.
4. Line art : élégance, un trait continu, marques premium.
5. Rendu 3D doux : produit héros, formes gonflées, ombres pastel.
6. Shape morph : une forme raconte tout, transitions sans coupe.
7. Sticker explainer : pédagogie, chiffres, « combien de… ? ».
8. Cyberpunk HUD : tech, trading, futuriste ; à doser, jamais sombre illisible.
9. Collage découpé : magazine, culture, affiches animées.
10. Aurora & glassmorphism : le style maison [nom], blanc/beige dépoli.
11. Bauhaus géométrique : beats graphiques, identité forte, peu de texte.
12. Synthwave / VHS 80s : nostalgie, musique, nuit néon.
13. Pixel art : jeu, rétro, jeune public.
14. Liquid motion : goutte, boisson, cosmétique, fluidité.
15. Variety captions 9:16 : sous-titres spectaculaires façon émission, hooks.

## Méthode de fabrication

- La page dessine n'importe quel instant : fonction renderAt(t) déterministe,
  aucune dépendance à l'horloge murale ; Chrome headless capture chaque frame,
  ffmpeg assemble image et son à la durée exacte.
- Le son est codé aussi : musique et effets synthétisés sur les mêmes repères
  temporels que l'image ; un son pour chaque action, discret, jamais de
  whoosh excessif.
- Structure du brief en quatre blocs : spécification de sortie, route
  technique, graine créative (histoire, marque, textes, couleurs), traits
  signature du style à garder reconnaissables au premier coup d'œil.
- Revue en deux passes avec grille notée : lisibilité du texte, rythme,
  fidélité au style, sync audio ; corriger puis re-rendre, ne pas livrer la
  première passe.

## Adaptation aux règles [nom]

- Sortie verticale 720x1280, jamais HD ni 1080x1920 ; durée selon le brief
  (pub [boulangerie] 30 s max, autres pubs 40 s min sauf consigne contraire).
- Textes en français budgétés avant rendu : libellés courts, zéro débordement,
  vérifiés sur frames extraites aux quatre coins.
- Glassmorphism blanc/beige lisible quand le style s'y prête ; jamais de
  dégradé violet par défaut ni de cartes répétitives.
- Assets uniquement CC0, OFL ou réels fournis ; polices OFL locales, jamais
  de fichier de police à licence inconnue ; aucun watermark.
- Voix off féminine naturelle synchronisée aux apparitions quand le brief
  l'exige ; garder la prise entière, synchroniser l'image sur la voix.

## Limites honnêtes

Le même prompt donne un film différent à chaque fois : la finition vient des
deux passes de revue, pas du premier rendu. Sans GPU, le rendu frame par
frame Chromium est lent : compositions courtes, arrière-plan, temps mesuré
annoncé après coup. Le style 3D passe par Blender Cycles CPU basse
échantillonnage, inserts courts seulement.

## Contrôles avant livraison

1. ffprobe : 720x1280, durée, audio présent et nivelé.
2. Planche contact relue : hook lisible en muet, texte sans débordement.
3. Sync voix/texte vérifiée aux repères, sons d'action présents mais discrets.
4. Style reconnaissable sans la légende ; sinon retravailler les traits signature.
