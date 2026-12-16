---
name: portrait-horreur-briquet-entite-ombre
description: "Use when: générer ou préparer le prompt d'un portrait d'horreur cinématique — visage éclairé par un briquet tenu près, entité originale générique à peine visible dans l'ombre derrière, chuchotant à l'oreille. Not for: personnage de film d'horreur reconnaissable, gore, ni personne réelle sans consentement."
---

# Portrait horreur briquet et entité dans l'ombre

La peur vient de la retenue : une flamme, un visage tendu, une présence à moitié cachée. L'entité est originale et générique, jamais la copie d'un personnage de film, et reste secondaire par rapport au visage.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche d'horreur fictive, couverture verticale 9:16, visuel de série sombre, image de base vidéo.
- Non : franchise d'horreur copiée, démon détaillé en pleine lumière, sang, enfant en danger, jump-scare graphique.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Sujet : référence consentie ou personnage original, regard droit caméra, tension lisible, peau légèrement en sueur, briquet générique tenu près du visage sans le brûler.
2. Flamme : source de lumière principale, reflets orange chauds et contrepoint bleu froid sur la peau, vacillement suggéré, aucun autre éclairage fort.
3. Entité : originale générique, variante cornes ou esprit aux yeux lumineux, à moitié cachée dans l'obscurité derrière l'épaule, posture de chuchotement, jamais nette ni centrale.
4. Décor : noir quasi total, aucun lieu identifiable, brume très légère en paramètre.
5. Ratio : vertical 9:16 par défaut pour cette famille, visage dans le tiers supérieur, entité dans l'ombre latérale.
6. Intensité : niveau de peur annoncé (suggéré par défaut) ; aucun gore, aucune blessure.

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
- Entité toujours originale : aucun costume, maquillage ou silhouette reconnaissable d'un film. Si [nom] nomme une référence, la traduire en traits génériques.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Portrait d'horreur cinématique photoréaliste de [sujet] tenant un briquet allumé près de son visage, flamme projetant une lumière orange dramatique et un contrepoint bleu froid sur sa peau en sueur, regard tendu droit vers la caméra. Derrière lui, à moitié cachée dans l'obscurité, une entité originale générique [variante : silhouette à cornes / esprit aux yeux verts lumineux] se penche comme pour chuchoter à son oreille, à peine visible dans l'ombre. Atmosphère glaçante, détails nets sur le visage, aucun texte, aucun logo, aucun filigrane, format [format]. »

Variantes : type d'entité générique, couleur des yeux lumineux, flamme plus ou moins proche, brume. Une seule entité, toujours secondaire ; si elle devient le sujet, régénérer plus sombre.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Entité : trop nette, centrale, reconnaissable d'une franchise, visage comique ou caricatural.
- Flamme et main : briquet déformé, doigts dans la flamme, lumière qui ne vient pas de la flamme.
- Visage : identité dérivée, sueur en gouttes de plastique, regard divergent.
- Ambiance : décor éclairé, gore apparu, texte ou logo d'affiche non demandé.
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
texte-vers-vidéo), aucun filigrane. Décomposer : flamme qui vacille, entité qui se penche très lentement, sujet immobile qui cligne des yeux une fois. Aucun sursaut, aucune apparition brusque en pleine lumière. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
