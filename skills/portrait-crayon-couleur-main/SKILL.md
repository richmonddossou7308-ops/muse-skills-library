---
name: portrait-crayon-couleur-main
description: "Use when: transformer un portrait téléversé en dessin aux crayons de couleur fait main, visage et sourire ressemblants adoucis par des traits de crayon texturés, ombrage en couches sur cheveux et vêtements, fond abstrait en hachures légères fondu dans le papier blanc. Not for: un portrait photoréaliste, une caricature qui déforme l'identité, ni le portrait d'une personne sans consentement."
---

# Portrait aux crayons de couleur, fait main

Traduction d'une photo en dessin traditionnel : la ressemblance
reste claire, la matière devient celle du crayon de couleur sur
papier. Moins photoréaliste, plus artistique, sans perdre la
personne.

## Entrées à fixer avant de générer

Demander seulement ce qui manque, ne rien inventer :

- **Portrait source** : [nom] lui-même, ou une personne avec
  consentement documenté. Sans photo, personnage original décrit
  en mots, jamais un sosie d'une personne réelle.
- **Cadrage** : celui de la photo par défaut, ou buste/visage
  demandé explicitement. Tenue et coiffure de la photo conservées
  sauf demande contraire.
- **Intensité du trait** : dessin doux et fondu par défaut, ou
  traits plus visibles et expressifs si demandé.
- **Format annoncé** : vertical 720×1280 par défaut chez [nom],
  ou format demandé. Taille réelle mesurée après génération.

## Rendu crayon, point par point

1. **Visage** : traits et sourire reconnaissables, modelé par
   couches de crayon superposées plutôt que par dégradé
   photographique ; peau en hachures fines et tons chauds mélangés,
   pas de surface lisse de photo retouchée. Aucune promesse de
   ressemblance exacte, le contrôle se fait à l'œil.
2. **Cheveux et vêtements** : ombrage en couches, sens du trait
   suivant les mèches et les plis, dégradés construits par
   superposition de couleurs, zones de lumière laissées en réserve
   de papier.
3. **Texture** : grain du papier visible, traits légèrement
   irréguliers, bords qui vibrent comme un vrai trait de main,
   aucune netteté vectorielle ni contour d'encre numérique.
4. **Fond** : abstrait, traits de crayon légers et hachures
   croisées subtiles autour du sujet, fondu progressif vers le
   papier blanc propre aux bords. Aucun décor inventé, aucun texte,
   aucun motif qui concurrence le visage.
5. **Palette** : couleurs du portrait source, légèrement
   adoucies par la matière crayon ; pas de saturation de photo
   publicitaire.

## Prompt de génération, par variables

Construire le prompt depuis les entrées, jamais recopier un prompt
tiers :

« Dessin aux crayons de couleur fait main d'après le portrait de
référence, [personne, identité et sourire préservés], visage modelé
en couches de traits de crayon texturés, cheveux et vêtements
ombrés en superposition de couleurs avec dégradés doux, grain de
papier visible, traits légèrement irréguliers authentiques, fond
abstrait en hachures croisées légères se fondant dans le papier
blanc, ressemblance claire, rendu artistique moins photoréaliste,
aucun texte, aucun filigrane. »

## Contrôle qualité, avant livraison

Rejeter et régénérer de façon ciblée si un point échoue :

- **Ressemblance** : la personne est reconnaissable, sourire et
  traits intacts ; si le visage devient générique, recommencer en
  renforçant la référence plutôt qu'en ajoutant du détail.
- **Matière** : traits de crayon et grain de papier réellement
  visibles à taille téléphone ; rejeter tout rendu qui retombe en
  photo filtrée ou en illustration numérique lisse.
- **Couches** : cheveux et vêtements en ombrage superposé, sens du
  trait cohérent, réserves de papier aux lumières.
- **Fond** : hachures légères fondues dans le blanc, aucun élément
  inventé, aucun texte apparu.
- **Coins et filigrane** : quatre coins inspectés, papier propre,
  aucun filigrane ni signature ajoutée sans demande.
- **Format** : dimensions mesurées conformes au format annoncé.

## Variantes sobres

- Intensité : fondu doux, traits affirmés, ou croquis couleur
  rapide avec zones inachevées assumées.
- Fond : blanc presque pur, halo de hachures colorées, ou bord de
  feuille visible comme une page de carnet.
- Cadrage : visage serré, buste, ou portrait avec mains si la
  photo source les montre.
- Signature : seulement si l'utilisateur fournit le texte exact,
  vérifié lettre par lettre, discrète en bas du dessin.

## Suite vidéo éventuelle

Si [nom] demande d'animer : image validée d'abord, puis
image-vers-vidéo, clips de 5 secondes, 720×1280, sans filigrane,
par exemple le dessin qui se trace progressivement ou un léger
zoom sur le grain du papier ; le visage ne doit pas se déformer.

## Interdits

- Portrait d'une personne sans consentement, ou identité présentée
  comme celle de [nom] alors que ce n'est pas lui.
- Caricature ou embellissement qui change l'identité, sauf demande
  explicite de style caricatural.
- Texte, signature ou filigrane ajoutés sans texte exact fourni.
- Livrer un rendu photoréaliste filtré en le présentant comme un
  dessin aux crayons.
