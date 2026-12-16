---
name: transposition-scene-1920-cafe-jazz-16mm
description: "Use when: réimaginer une scène ou photo de référence transposée en 1920 dans un café classique avec musiciens de jazz, éclairage cinématique et perspective grand-angle 16 mm, sujet et composition source préservés. Not for: restauration photo fidèle sans changement d'époque, portrait studio moderne, ni copie d'une affiche ou d'un film existant."
---

# Transposition de scène — 1920, café jazz, 16 mm

Transformer une scène existante en version 1920 sans perdre ce qui la
rend reconnaissable : même sujet, même pose ou action, même logique de
composition, mais décor, vêtements, lumière et musique d'époque. Le
résultat doit se lire en une seconde sur téléphone : « la même scène,
un siècle plus tôt, dans un café où joue un groupe de jazz ».

## Entrées à réunir avant de générer

1. **Scène source** : photo ou description précise (sujet, pose,
   cadrage, rapport sujet/fond). Sans source, décrire la scène en une
   phrase avant tout prompt.
2. **Identité** : si un visage reconnaissable est conservé, seulement
   [nom] ou une personne avec consentement documenté. Sinon,
   personnage original décrit par traits génériques.
3. **Format annoncé** : orientation et usage (affiche verticale,
   couverture, image de base vidéo). Par défaut vertical si l'image
   doit ensuite partir en image-vers-vidéo 720×1280, 5 secondes.
4. **Paramètres choisis** : nombre de musiciens, instruments,
   ambiance (jour enfumé, nuit lampe chaude, noir et blanc ou couleur
   délavée), place du sujet (premier plan, table, scène).

Question minimale si une entrée manque ; ne jamais inventer un visage,
un nom d'enseigne, un prix ou une date lisible pour combler.

## Ce qui est préservé, ce qui est transposé

**Préservé de la source** : sujet principal, pose/action, direction
du regard, hiérarchie des plans, point focal. Si la source est un
duo ou un groupe, garder le nombre de personnes du premier plan.

**Transposé en 1920** :

- Vêtements : costumes trois-pièces, robes droites à taille basse,
  chapeaux feutre ou cloches, chaussures à lacets ou escarpins à
  bride ; tissus mats, pas de logos, pas de sneakers, pas de denim
  moderne déchiré.
- Café classique : tables rondes marbre ou bois, chaises bistrot,
  comptoir zinc ou bois sombre, miroirs, appliques et lampes à abat-
  jour, menuisierie et moulures, fenêtre à petits carreaux. Aucune
  enseigne lisible inventée : enseignes floues, hors champ ou
  typographie d'époque sans mot déchiffrable.
- Accessoires : tasses porcelaine, journaux pliés sans titre lisible,
  gramophone ou piano droit, cendriers et fumée légère seulement si
  l'ambiance le demande et sans voiler les visages.
- Interdits d'anachronisme : smartphone, écran, néon moderne, LED,
  plastique brillant, montre connectée, casque audio, logo de marque,
  code QR, mobilier scandinave contemporain.

## Musiciens de jazz, sans foule illisible

- **2 à 4 musiciens maximum** en arrière-plan ou plan moyen, chacun
  avec un instrument lisible : contrebasse, trompette ou cornet,
  clarinette ou saxophone, piano, batterie réduite (caisse claire,
  grosse caisse, cymbale). Banjo ou guitare arch-top en variante.
- Mains sur l'instrument plausibles : doigts sur pistons, clés ou
  cordes ; embouchure en contact pour les cuivres. Un instrument mal
  tenu se voit immédiatement, c'est un motif de rejet.
- Les musiciens servent le décor : légèrement moins nets que le sujet,
  jamais de visage plus grand ou plus éclairé que le sujet principal,
  aucun membre fusionné entre voisins.
- Variantes paramétrées : trio piano-contrebasse-batterie (sobre),
  quartet avec trompette (festif), chanteuse ou chanteur au micro
  ancien sur pied seulement si demandé. Changer d'époque, de lieu ou
  de musique reste possible en variante, mais le cœur par défaut est
  1920, café, jazz.

## Perspective 16 mm, distorsion contrôlée

Le 16 mm est un grand-angle : il élargit l'espace, accentue la
profondeur entre premier plan et fond, et étire ce qui touche les
bords. À formuler dans le prompt comme un choix, pas comme un défaut :

- Sujet **près du centre**, jamais collé au bord, pour éviter visage
  ou mains déformés ; les lignes du café (comptoir, rangée de tables,
  plafond) convergent et donnent la profondeur.
- Premier plan d'accroche possible : bord de table, tasse, dossier de
  chaise légèrement flou, qui ancre la perspective sans masquer.
- Hauteur d'appareil à hauteur de table ou légèrement basse pour le
  côté cinématique ; éviter le plongé qui écrase les musiciens.
- Si la distorsion déforme le sujet, resserrer le cadrage ou passer
  en variante 24 mm en le disant, plutôt que livrer un visage étiré.

## Éclairage cinématique d'époque

- Source motivée : fenêtres latérales le jour, lampes chaudes et
  appliques la nuit ; contraste doux, noirs profonds mais visages
  lisibles, halo léger dans la fumée ou la poussière si présent.
- Palette : bruns, crème, vert bouteille, laiton, noir ; couleur
  légèrement délavée façon film ancien, ou noir et blanc argenté en
  variante. Jamais de dégradé violet/bleu moderne ni de néon.
- Grain fin optionnel, vignettage léger ; pas de flou de mouvement sur
  le sujet principal.

## Prompt construit par variables

Assembler dans cet ordre, en remplaçant les variables, sans copier de
prompt tiers :

1. Sujet et action préservés de la source, identité selon consentement.
2. Transposition : « en 1920, café classique », vêtements et décor
   d'époque listés concrètement.
3. Musiciens : nombre, instruments, placement en arrière-plan.
4. Caméra : « grand-angle 16 mm, sujet centré, profondeur de café,
   distorsion de bord contrôlée ».
5. Lumière : source motivée, palette, grain.
6. Interdits : anachronismes, texte lisible inventé, logos, filigrane,
   foule, membres fusionnés.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces points échoue :

- Sujet reconnaissable et fidèle à la source, visage non déformé par
  le grand-angle, mains correctes.
- Zéro anachronisme visible ; zéro texte, enseigne, prix ou date
  lisible inventé ; zéro logo moderne.
- Instruments tenus correctement, musiciens lisibles sans foule,
  aucun membre fusionné.
- Composition lisible à taille téléphone : sujet d'abord, café et
  jazz ensuite.
- Quatre coins sans filigrane ; format conforme à celui annoncé.
- Si l'image sert de base vidéo : sujet et décor stables, marge pour
  un clip image-vers-vidéo 720×1280 de 5 secondes, aucun élément
  essentiel collé au bord.

Livrer avec le format mesuré et, si le chat peut ne pas afficher
l'image, un lien direct téléchargeable. Dire franchement ce qui a été
transposé et ce qui reste approximatif plutôt que promettre une
reconstitution historique exacte : c'est une évocation d'époque, pas
un document d'archive.
