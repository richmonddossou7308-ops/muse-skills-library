---
name: portrait-profil-split-lighting-or-bleu
description: "Use when: générer ou préparer le prompt d'un portrait de profil en gros plan avec split-lighting — lumière dorée chaude sur le haut du visage, bleu néon froid sur mâchoire et cou, regard contemplatif vers le haut, fond sombre minimaliste. Not for: portrait de face éclairé uniformément, headshot neutre, ni personne réelle sans consentement."
---

# Profil gros plan split-lighting or et bleu néon

Obtenir un profil haute mode à deux températures de lumière : l'or sculpte le haut du visage, le bleu souligne la mâchoire, l'œil reste le point net et l'identité n'est ni lissée ni embellie.

## Quand l'utiliser / ne pas l'utiliser

- Oui : couverture artiste, affiche verticale, visuel musical, image de base vidéo contemplative.
- Non : photo d'identité, éclairage beauté uniforme, effet néon cyberpunk chargé, retouche qui efface l'âge.

## Entrées à fixer avant de générer

Annoncer le format avant toute génération et ne rien inventer :

1. Sujet : référence consentie ou personnage original, profil strict ou trois-quarts léger, regard vers le haut et hors champ, expression contemplative.
2. Split-lighting : or chaud et vibrant sur front/tempe/haut de joue ; bleu néon froid et doux sur mâchoire, cou et bord inférieur ; frontière entre les deux zones progressive, jamais une ligne dure sauf demande.
3. Netteté : mise au point sur l'œil visible, peau texturée, pores et détails réels conservés, aucun lissage plastique.
4. Fond : sombre, minimaliste, uni ou dégradé très doux, aucun décor ni enseigne néon lisible par défaut.
5. Couleurs : saturation de l'or et du bleu en paramètres ; garder les tons de peau crédibles aux frontières.
6. Cadrage : gros plan profil, espace devant le regard, ratio annoncé.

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
- Ne jamais promettre un pourcentage de ressemblance ; viser la fidélité, vérifier le résultat, régénérer si l'identité dérive.

## Prompt de génération, construit par variables

Assembler dans cet ordre, en remplaçant chaque variable par la valeur fixée :

« Portrait de profil en gros plan, photoréaliste et cinématique, de [sujet], regard contemplatif vers le haut et hors champ. Éclairage divisé dramatique : lumière dorée chaude et lumineuse sur le haut du visage, lumière bleu néon froide et douce sur la mâchoire et le cou, transition progressive entre les deux zones. Mise au point nette sur l'œil, peau texturée et naturelle sans embellissement, fond sombre minimaliste, ambiance haute mode mélancolique et éthérée, aucun texte, aucun logo, aucun filigrane, format [format]. »

Variantes : couple de couleurs (or/bleu par défaut, ambre/turquoise, rose/violet), profil strict ou trois-quarts, regard plus ou moins levé. Une seule variante à la fois.

Variante rim/fill colorée : sujet de trois-quarts ou face, sweat ou tenue
sombre, regard latéral, liseré lumineux orange/jaune d'un côté dessinant
le contour du visage et de l'épaule, remplissage vert doux du côté opposé,
fond noir studio, contraste fort. Mêmes contrôles : frontière progressive,
peau texturée, aucun néon lisible en fond, identité préservée. En vidéo,
basculer lentement l'intensité rim vers fill sans déplacer le sujet.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si l'un de ces défauts apparaît :

- Lumière : frontière dure en masque, or qui brûle le front, bleu qui teinte toute la peau en cyan.
- Œil et profil : œil flou ou dédoublé, nez/lèvres déformés, second œil apparu en profil strict.
- Peau : lissage plastique, texture effacée, rides et détails supprimés contre la demande.
- Fond : enseigne, texte ou décor néon non demandé, halo artificiel autour de la tête.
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
texte-vers-vidéo), aucun filigrane. Décomposer : très lent travelling latéral ou bascule de lumière or vers bleu, clignement unique, regard qui se lève légèrement. Aucun mouvement de tête brusque. Vérifier durée,
résolution, coins et lien direct téléchargeable avant envoi.
