---
name: poster-triple-role-meme-personne
description: "Use when: créer ou préparer le prompt d'une affiche où la même personne apparaît trois fois dans trois activités ou métiers, expressions différentes, tenue commune, composition centre/gauche/droite lisible. Not for: trois personnes différentes présentées comme une, titre inventé, ni personne réelle sans consentement."
---

# Poster triple rôle, même personne trois activités

Le défi est l'identité triple : même visage, même tenue de base, même signe distinctif éventuel, mais trois actions et trois expressions clairement séparées et lisibles en une seconde.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche humoristique ou de série, visuel « homme à tout faire », couverture verticale, image de base vidéo.
- Non : montage de trois inconnus, activités dangereuses, texte explicatif ajouté, tatouage imposé non demandé.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Personne unique : référence consentie ou personnage original, répliquée trois fois avec identité, coiffure et morphologie constantes.
2. Activités : trois rôles fixés avant génération (par défaut cuisine, vaisselle, laverie), chacun avec son accessoire tenu correctement : louche/poêle, assiette/éponge, linge/machine.
3. Expressions : une par rôle, annoncées (joyeux, fatigué, neutre par défaut), sueur/effort dosés sans caricature.
4. Tenue commune : même tenue de base pour les trois (débardeur clair, short, sandales par défaut, paramètres libres) ; tatouage identique seulement s'il est fourni ou demandé, même emplacement les trois fois.
5. Composition : un personnage au centre, un à gauche, un à droite, échelles égales, aucun chevauchement qui fusionne les corps, fond de décor partagé cohérent.
6. Texte : aucun titre par défaut ; titre seulement fourni, une fois, lisible. Ratio affiche annoncé.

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
- Vérifier les trois visages un par un : une seule identité dérivée suffit à rejeter l'image.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Affiche de film photoréaliste montrant la même personne, [sujet], en trois exemplaires côte à côte dans le même décor : à gauche [activité 1, accessoire, expression], au centre [activité 2, accessoire, expression], à droite [activité 3, accessoire, expression]. Même visage, même coiffure, même tenue [description] pour les trois, effort et sueur légers, lumière cinématique chaude, composition équilibrée et lisible, aucun titre, aucun texte, aucun logo, aucun filigrane, format [format]. »

Variantes : trio d'activités, expressions, décor unique ou trois fonds séparés par la lumière, tenue. Garder trois rôles maximum pour rester lisible sur téléphone.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Identité : trois visages différents, âges ou coiffures incohérents, signe distinctif absent ou déplacé.
- Accessoires : louche/assiette/linge fusionnés aux mains, machine à laver impossible, objets en double.
- Corps : bras traversant le voisin, jambes fusionnées, échelles différentes entre exemplaires.
- Expressions : trois fois la même, ou grimaces caricaturales non demandées.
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
texte-vers-vidéo), aucun filigrane. Décomposer : chaque exemplaire fait son geste en boucle courte, caméra fixe ou léger zoom arrière révélant le trio. Les trois identités restent stables, aucun morphing entre rôles. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
