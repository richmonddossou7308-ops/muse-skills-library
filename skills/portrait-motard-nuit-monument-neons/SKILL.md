---
name: portrait-motard-nuit-monument-neons
description: "Use when: générer ou préparer le prompt d'un portrait de motard la nuit en ville — moto générique phare allumé, rue vide, monument repère flou en fond, bokeh de néons, ambiance affiche d'action. Not for: publicité de marque moto, conduite dangereuse mise en avant, ni personne réelle sans consentement."
---

# Portrait motard de nuit devant monument et néons

Version nuit et urbaine du portrait motard : le phare éclaire la route, le monument situe la scène sans devenir carte postale, les néons restent du bokeh et non des enseignes lisibles.

## Quand l'utiliser / ne pas l'utiliser

- Oui : affiche verticale, visuel de personnage, couverture, image de base vidéo nocturne.
- Non : course illégale glorifiée, logo de constructeur, monument copié comme photo touristique nette, foule.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Sujet : référence consentie ou personnage original, expression sérieuse et concentrée, tenue paramétrée (t-shirt ajusté, pantalon sombre) ; musculature seulement si demandée, sans exagération.
2. Moto : générique sans logo, guidon tenu à deux mains, phare allumé éclairant la route devant, reflets sur le réservoir.
3. Décor : rue urbaine vide la nuit, monument repère en fond légèrement flou ; ville/monument en paramètres fournis, sinon architecture monumentale générique.
4. Lumière : phare en source principale basse, néons colorés en bokeh derrière, lampadaires flous, contraste cinématique.
5. Sécurité visuelle : casque proposé par défaut si la moto est en mouvement ; pose à l'arrêt ou allure lente assumée, jamais de cascade.
6. Cadrage : plan moyen ou plein corps moto comprise, ratio annoncé, monument visible sans écraser le sujet.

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
- Aucun lieu ni monument figé dans la skill : valeur seulement si [nom] la fournit. Aucune enseigne néon lisible par défaut.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Portrait cinématique nocturne de [sujet] sur une moto générique sans logo, rue urbaine vide, phare allumé éclairant la route, mains fermes sur le guidon, expression sérieuse et concentrée, tenue [description]. En fond, [monument ou architecture monumentale générique] légèrement flou, bokeh de lampadaires et de néons colorés, ambiance affiche d'action urbaine, énergie et liberté, peau et tissus texturés, aucun texte lisible, aucun logo, aucun filigrane, format [format]. »

Variantes : monument fourni ou générique, couleur dominante des néons, moto à l'arrêt pied au sol ou allure lente, plan serré ou large. Pour la route de jour forestière, utiliser la skill motard route existante.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Moto : roues/guidon déformés, phare éteint ou double, mains hors guidon, logo apparu.
- Fond : monument net comme carte postale, enseignes lisibles, foule ou trafic non demandés.
- Lumière : jour déguisé en nuit, néons qui teintent toute la peau, visage noyé dans le noir.
- Sujet : musculature caricaturale, identité dérivée, pose de cascade dangereuse.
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
texte-vers-vidéo), aucun filigrane. Décomposer : moto qui avance lentement vers la caméra ou caméra qui recule, bokeh qui défile, phare stable. Aucune vitesse excessive, aucun slalom. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
