---
name: portrait-militaire-porte-avions-embarquement
description: "Use when: générer ou préparer le prompt d'un portrait en tenue de combat devant un porte-avions au port, sac à dos, soldats flous en embarquement derrière, patchs génériques ou fournis. Not for: insigne ou drapeau réel non fourni, propagande, arme pointée, ni personne réelle sans consentement."
---

# Portrait militaire embarquement porte-avions

Portrait de départ en mission : sujet net et fier au premier plan, navire et embarquement en fond flou qui racontent sans voler la scène. Aucun insigne réel inventé.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche de personnage, visuel de départ/aventure, couverture verticale, image de base vidéo.
- Non : recrutement officiel d'une armée réelle, drapeau/insigne copié, scène de combat, arme en héros.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Sujet : référence consentie ou personnage original, pose stylisée debout, expression déterminée, taille/morphologie seulement si fournies.
2. Tenue : tenue de combat complète générique, sac à dos de randonnée militaire générique, aucun camouflage de pays identifiable par défaut.
3. Patchs : drapeau et insigne seulement si [nom] les fournit exactement ; sinon patchs unis sans symbole lisible, jamais d'insigne inventé.
4. Décor : porte-avions générique au port derrière, soldats flous en file d'embarquement, aucun nom de navire lisible, aucune arme pointée.
5. Lumière : jour clair ou golden hour de quai, contraste cinématique, sujet détaché du fond par la netteté.
6. Cadrage : plein corps ou plan moyen, navire visible au-dessus des épaules, ratio annoncé.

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
- Aucune armée, aucun pays, aucun grade figés dans la skill ; valeurs seulement fournies. Pas d'arme en main par défaut.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Portrait photoréaliste de [sujet] en tenue de combat générique complète, sac à dos militaire générique sur le dos, pose debout stylisée et déterminée devant un porte-avions générique au port. Derrière lui, des soldats flous embarquent en file, lumière de quai cinématique, patchs [unis sans symbole / fournis exactement], détails textiles réalistes, aucun nom de navire lisible, aucun texte, aucun logo, aucun filigrane, format [format]. »

Variantes : heure du jour, pose de profil ou face, navire plus ou moins présent, patchs fournis ou unis. Ne jamais ajouter grade, médaille ou arme non demandés.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Insignes : drapeau/insigne inventé ou d'un pays non fourni, texte illisible sur patchs, médailles apparues.
- Décor : navire devenu paquebot, soldats nets qui volent la scène, nom de navire lisible.
- Tenue et sac : bretelles fusionnées, camouflage incohérent, sac flottant sans contact.
- Sujet : pose de combat, arme apparue, identité dérivée, proportions caricaturales.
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
texte-vers-vidéo), aucun filigrane. Décomposer : file d'embarquement floue qui avance, sujet immobile regardant la caméra, léger vent sur la tenue. Aucun salut ou geste militaire non demandé. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
