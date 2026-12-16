---
name: action-frappe-foot-stade-nuit
description: "Use when: générer ou préparer le prompt d'une action football photoréaliste — frappe en mi-air sous projecteurs de stade nuit, ballon en flou de mouvement, angle bas, maillot générique ou club paramétré. Not for: poster multivues, logo de club reproduit, joueur réel sans consentement, ni lien promotionnel."
---

# Action frappe de football mi-air stade nuit

Une seule action, un seul instant : le pied rencontre le ballon en l'air, projecteurs et foule floue donnent l'échelle. Distincte du poster football multivues du lot 1.

## Quand l'utiliser / ne pas l'utiliser

- Oui : visuel d'action sportive, couverture 4:5 ou verticale, affiche de match fictif, image de base vidéo.
- Non : écusson de club copié, joueur célèbre identifiable, score ou texte inventé, lien promo dans l'image.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Joueur : référence consentie ou personnage original, frappe en mi-air corps en extension, expression d'effort, tenue de match paramétrée.
2. Maillot : générique aux couleurs fournies par défaut ; club nommé seulement si [nom] le fournit pour usage privé, sans reproduire d'écusson fidèle.
3. Ballon : au contact du pied ou juste parti, motion blur léger, aucun logo de marque lisible.
4. Stade : nuit, projecteurs éblouissants maîtrisés, foule floue en tribunes, pelouse détaillée, aucun panneau publicitaire lisible.
5. Angle : bas, focale type 85 mm comme indication, joueur détaché sur le ciel de stade.
6. Ratio : 4:5 par défaut pour cette famille, paramètres de style traduits en rendu photoréaliste ; autre ratio si demandé.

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
- Aucun lien, aucun texte promotionnel, aucun score inventé dans l'image ; club et couleurs en paramètres cohérents entre eux.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Action football photoréaliste de nuit : [joueur] en maillot [couleurs génériques] frappant un ballon en mi-air, corps en extension, angle bas, projecteurs de stade éblouissants, foule floue en tribunes, pelouse détaillée, léger motion blur sur le ballon et le pied, ambiance de grand match fictif, aucun texte, aucun logo, aucun filigrane, format 4:5. »

Variantes : couleurs de maillot, frappe acrobatique ou volée simple, pluie légère, ratio 4:5 ou vertical. Pour quatre vues et grand numéro, utiliser la famille poster football du lot 1.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Action : pied traversant le ballon, jambes fusionnées, corps en lévitation sans logique de saut.
- Maillot : écusson copié, sponsor inventé, couleurs incohérentes avec le club choisi.
- Stade : panneaux lisibles, foule nette déformée, projecteurs en soleils multiples.
- Ballon : déformé en œuf, logo de marque, motion blur sur tout le joueur.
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
texte-vers-vidéo), aucun filigrane. Décomposer : frappe au ralenti relatif, ballon qui part, foule floue qui réagit, caméra basse quasi fixe. Un seul contact pied-ballon, aucun replay graphique. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
