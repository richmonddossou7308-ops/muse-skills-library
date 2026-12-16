---
name: composition-groupe-salon
description: "Use when: générer ou préparer le prompt d'une photo de groupe composée dans un salon — personnage central entouré de cinq personnes aux poses détaillées, lumière intérieure chaude. Not for: groupe de célébrités, poses sexualisées, ni personnes réelles sans consentement."
---

# Composition groupe salon personnage central

Le défi est le nombre : six personnes distinctes, poses variées mais lisibles, personnage central évident. Ethnicité, âge et tatouages sont des paramètres, jamais supposés.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche de série ou comédie, visuel de groupe fictif, couverture verticale ou horizontale, image de base vidéo.
- Non : sosies de célébrités, foule anonyme, poses vulgarisées, intérieur de marque identifiable.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Personnage central : référence consentie ou personnage original, assis jambes croisées par défaut, tenue paramétrée, regard caméra.
2. Groupe : cinq personnes adultes originales ou consenties autour de lui, poses fixées une par une avant génération (assise, appuyée, debout derrière), chacune distincte.
3. Paramètres par personne : âge adulte, ethnicité et tatouages seulement s'ils sont fournis, tenues coordonnées sans uniformité, aucune pose sexualisée.
4. Salon : intérieur bois ou moderne générique, canapé et fauteuils crédibles, aucun écran lisible ni logo.
5. Lumière : intérieure chaude et égale, tous les visages lisibles, aucune personne dans l'ombre complète.
6. Cadrage : groupe entier dans le cadre, ratio annoncé selon usage, hiérarchie claire vers le centre.

## Identité, marques et sécurité

- Photo de référence d'une personne reconnaissable : uniquement [nom]
  lui-même ou une personne avec consentement documenté pour cet usage.
  Un prompt « femme » part de la référence de cette femme, jamais du
  visage de [nom], et inversement.
- Fidélité faciale élevée sans promettre « 100 % » : aucun générateur ne
  la garantit. Peau texturée et naturelle, pas d'embellissement qui change
  la personne, âge/coiffure/traits distinctifs conservés sauf demande
  explicite. Richo, quand c'est Richo, reste clean-shaven.
- Noms, marques, lieux, cultures, âge, taille, musculature et tatouages
  sont des paramètres fournis par [nom] pour la génération ; par
  défaut, générique, aucun logo inventé, aucun texte non demandé.
- Format annoncé avant génération : vertical 9:16 (720×1280) par défaut
  pour les usages de [nom], 16:9 ou autre ratio seulement si demandé.
  Aucun filigrane, jamais, y compris dans les coins.
- Six identités adultes distinctes ; vérifier chaque visage et chaque main, un seul défaut visible suffit à régénérer.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Photo de groupe photoréaliste dans un salon [style] : [personnage central] assis jambes croisées au centre, entouré de cinq personnes adultes aux poses variées et détaillées [poses fixées], tenues coordonnées [palette], expressions naturelles, lumière intérieure chaude, tous les visages nets et distincts, ambiance conviviale de série, aucun texte, aucun logo, aucun filigrane, format [format]. »

Variantes : nombre de personnes réduit si lisibilité faible, palette de tenues, salon bois ou moderne, ratio horizontal pour groupe large. Ne pas dépasser six personnes.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Visages : dupliqués, fusionnés, âges incohérents, une personne floue ou cachée.
- Corps et mains : bras traversant les voisins, mains en trop, jambes fusionnées au canapé.
- Poses : vulgarisées, rigides de photo de classe, personnage central perdu dans le groupe.
- Décor : écran lisible, logo, tatouages inventés ou déplacés.
- Cadre et finition : sujet lisible à taille téléphone, tête/mains/pieds
  non coupés sans intention, aucun texte, logo ou filigrane non demandé,
  proportions tête/corps naturelles, mains et doigts anatomiquement justes.

## Déroulé pas à pas

1. Confirmer la variante, le ratio et l'usage final (affiche, couverture,
   réseaux, image de base vidéo) avant de générer quoi que ce soit.
2. Fixer chaque paramètre de la section Entrées ; toute valeur non
   fournie par [nom] reste générique, jamais inventée en silence.
3. Assembler le prompt par variables dans l'ordre donné, en gardant
   l'identité, la pose et la lumière comme priorités absolues.
4. Générer une première image, puis la contrôler point par point avec
   la section Contrôle qualité, à taille téléphone et en zoom visage.
5. Corriger un seul défaut à la fois par régénération ciblée ; ne pas
   empiler les variantes sur une image déjà défectueuse.
6. Livrer avec le format annoncé, sans filigrane, et ne proposer la
   suite vidéo que si [nom] la demande.

## Suite vidéo éventuelle

Si [nom] demande ensuite une vidéo : partir de cette image comme image
de base, clip image-vers-vidéo de 5 secondes en 720×1280 (720p, jamais
texte-vers-vidéo), aucun filigrane. Décomposer : rires et regards qui se croisent, personnage central qui sourit à la caméra, caméra fixe ou très lent recul. Aucun déplacement qui fusionne les corps. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
