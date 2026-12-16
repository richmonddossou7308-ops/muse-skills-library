---
name: portrait-desert-epique-cinematique
description: "Use when: générer ou préparer le prompt d'une image épique d'un personnage debout dans un désert — dune, coucher de soleil doré, foulard au vent, plan large cinématique, affiche ou image de base pour vidéo verticale. Not for: portrait studio, paysage sans personnage, scène urbaine, ou reproduction d'une personne réelle sans consentement."
---

# Portrait désert épique cinématique

Transformer une demande du type « vieil homme, tenue de désert, foulard au vent,
dune, coucher de soleil doré, horizon vaste, plan large épique » en image
utilisable : personnage crédible, lumière cohérente, composition lisible sur
téléphone, aucun texte ni logo, prête à servir d'image de base.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche épique personnage + paysage désertique, couverture verticale,
  image de base pour un clip image-vers-vidéo, variante d'âge ou de tenue.
- Non : portrait d'identité, photo produit, paysage seul sans personnage
  (utiliser une skill paysage), scène historique documentaire exigeant des
  faits vérifiés, personne réelle reconnaissable sans consentement.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Personnage : âge apparent, silhouette, posture, expression. Par défaut le
   prompt d'origine : homme âgé, posture debout calme et assurée.
2. Tenue : couches de désert rugueuses, matières (toile, laine, cuir usé),
   couleurs sourdes qui se détachent du sable. Aucune marque, aucun logo.
3. Foulard : couleur, longueur, sens et force du vent. Le vent qui soulève le
   foulard doit aussi orienter poussière, sable et tout tissu libre.
4. Paysage : dune unique ou erg vaste, crête nette, échelle du personnage
   face à l'horizon, présence ou non d'éléments secondaires (rocher, arbuste
   sec, traces de pas) — peu, et jamais d'objet moderne par défaut.
5. Lumière : heure exacte (coucher de soleil doré par défaut), position du
   soleil dans le cadre, contre-jour ou trois-quarts, ombre portée longue et
   cohérente avec la direction du vent et du soleil.
6. Format : vertical 720×1280 par défaut pour les usages de [nom] ;
   horizontal seulement si demandé explicitement. Aucun filigrane, jamais.

## Identité et consentement

- Personnage original décrit par traits génériques : toujours autorisé.
- Photo de référence d'une personne reconnaissable : uniquement [nom]
  lui-même ou une personne avec consentement documenté pour cet usage.
- Ne jamais attribuer au personnage une ethnie, une nationalité, une religion
  ou un métier « typique du désert » que la demande ne donne pas. Décrire ce
  qui se voit : âge, tenue, posture, lumière — pas un stéréotype.
- Si un accessoire culturel précis est demandé, le traiter comme un élément
  de costume nommé par l'utilisateur, sans l'étendre en caricature.

## Construction du prompt

Assembler dans cet ordre, en gardant chaque bloc court et concret :

1. Sujet et posture : qui, âge apparent, debout sur la crête, regard vers
   l'horizon ou vers l'objectif, mains visibles et naturelles.
2. Tenue et foulard : matières, usure, foulard soulevé par un vent latéral
   constant, aucun tissu qui traverse le visage.
3. Décor et échelle : dune brûlée par le soleil, crête diagonale, horizon
   vaste et dégagé, personnage petit mais lisible dans le tiers fort du cadre.
4. Lumière et couleur : soleil bas doré, tons chauds, ciel en dégradé naturel
   du doré vers le bleu profond en haut du cadre, ombres chaudes non bouchées.
5. Optique : plan large cinématique, focale courte sans déformation du visage,
   profondeur de champ qui garde personnage et crête nets.
6. Texture : sable grainé, tissu tissé, peau marquée par l'âge et le soleil,
   réalisme photographique, aucun rendu plastique ou « jeu vidéo ».
7. Interdits explicites : aucun texte, aucune enseigne, aucun logo, aucun
   filigrane, aucun personnage supplémentaire, aucun objet moderne.

## Composition lisible sur téléphone

- Silhouette du personnage détachée du fond : bord de crête ou ciel clair
  derrière la tête, jamais tête fondue dans une zone de même valeur.
- Le foulard au vent crée la diagonale de mouvement ; il ne doit ni sortir
  du cadre de façon accidentelle ni masquer le visage.
- Vérifier à taille téléphone : on doit lire en une seconde « personnage,
  dune, soleil couchant ». Si le personnage devient une tache, resserrer
  le plan plutôt qu'ajouter des détails.
- Laisser une zone calme (ciel ou sable) si un titre doit être ajouté ensuite
  en montage ; ne jamais demander au modèle d'écrire le titre dans l'image.

## Variantes sans perdre le cœur

Le cœur non négociable : personnage debout, désert vaste, lumière dorée
rasante, tissu au vent, échelle épique. Variantes autorisées :

- Âge et personnage : jeune voyageuse, enfant accompagné, duo lointain —
  mêmes règles d'identité et de consentement.
- Heure : aube rose, midi écrasant à ombres courtes, crépuscule bleu —
  réaccorder ombres, ciel et température de couleur à chaque fois.
- Paysage : erg de dunes, désert de pierre, plaine de sel, canyon lointain.
- Posture : marche lente sur la crête, assis face à l'horizon, bâton de
  marche — mains et appuis toujours anatomiquement plausibles.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces points échoue :

- Visage déformé, yeux asymétriques, âge incohérent avec les mains.
- Mains à doigts en trop, foulard fusionné au cou ou au visage.
- Ombre portée opposée au soleil, double ombre, lumière sans source lisible.
- Vent contradictoire : foulard d'un côté, poussière et tissus de l'autre.
- Horizon penché sans intention, crête qui coupe le personnage aux genoux.
- Texte, logo, filigrane ou signature apparus dans un coin — vérifier les
  quatre coins à pleine taille.
- Peau ou sable en rendu plastique, couleurs saturées façon affiche de jeu.

Corriger un défaut à la fois dans le prompt (posture, lumière ou cadrage),
pas tout réécrire : chaque régénération complète réintroduit des défauts
déjà éliminés.

## Passage en vidéo

Si l'image sert de base à un clip : livrer d'abord l'image fixe validée,
puis clip image-vers-vidéo de 5 secondes en 720×1280, mouvement lent du
foulard et de la poussière, caméra quasi fixe ou très lent travelling,
aucun texte incrusté, aucun filigrane. Ne jamais partir d'un prompt
texte-vers-vidéo quand l'image de base existe.

## Livraison

- Annoncer format, orientation et usage prévu avec l'image.
- Fournir un lien direct téléchargeable quand l'aperçu du chat peut échouer.
- Dire ce qui a été paramétré par rapport à la demande d'origine et ce qui
  reste modifiable en une variante (âge, heure, paysage, posture).
