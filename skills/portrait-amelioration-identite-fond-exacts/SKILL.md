---
name: portrait-amelioration-identite-fond-exacts
description: "Use when: améliorer un portrait en gardant identité géométrie expression et fond strictement identiques, peau réelle et lumière cinématique. Not for: nouveau fond, visage embelli différent, glow artificiel, ni peau lissée plastique."
---

# Amélioration portrait, identité et fond exacts

Améliorer ne veut pas dire remplacer : même personne, même fond, meilleure lumière.

## Quand l'utiliser / ne pas l'utiliser

- Oui : sujet 164+165 du lot 9, réécriture originale paramétrée selon
  les règles de [nom].
- Non : copie du prompt source, marque ou franchise imposée par
  défaut, personne réelle sans consentement, filigrane.

## Entrées à fixer avant de générer

1. Portrait source verrouillé : géométrie du visage, expression, coiffure, fond et composition identiques.
2. Aucun objet ajouté, retiré ou déplacé ; nettoyage léger seulement.
3. Rendu paramétré : objectif portrait 85 mm, ouverture large, ISO bas, profondeur faible, focus visage ; appareil paramétré jamais imposé.
4. Lumière même direction que source, adoucie : hautes lumières chaudes, ombres froides, microcontraste, grain film léger.
5. Peau réelle pores et imperfections, yeux détaillés reflets naturels, cheveux brin par brin.

Règles communes : identité préservée sans beautification changeant la
personne, peau texturée réaliste quand photoréaliste, proportions et
mains contrôlées, texte éventuel exact une seule fois lisible, aucun
filigrane par défaut, Richo clean-shaven quand c'est Richo, sujets
femmes depuis leur propre référence, adultes, tenues sobres par
défaut paramétrées.

## Prompt de génération, construit par variables

« Améliorer le portrait [source] sans rien changer : même identité géométrie expression fond composition, rendu objectif 85 mm profondeur faible, lumière même direction adoucie cinématique, peau réelle pores grain léger, aucun fond nouveau, aucun glow, aucun filigrane. »

Variante nettoyage peau plus poussé sur demande explicite. Variante noir et blanc. Jamais de beautification changeant la personne.

## Préparation de la référence

- Choisir une référence nette, sujet entier visible.
- Noter identité, tenue et éléments à verrouiller.
- Fixer ratio 9:16, fond, lumière et paramètres nommés.
- Garder la source visible pendant le contrôle.
- Préparer une régénération ciblée d'un seul défaut à la fois.

## Contrôle qualité avant livraison

Rejeter et régénérer de façon ciblée si un défaut apparaît :

- Superposable à la source.
- Fond strictement identique.
- Peau texturée, pas lissée.
- Expression inchangée.
- Anatomie : doigts ou membres en trop, mains déformées.
- Finition : texte inventé, logo non fourni ou filigrane présents.

## Corrections ciblées fréquentes

- Visage embelli différent : revenir géométrie source.
- Fond modifié : exiger fond identique pixel logique.
- Peau plastique : restaurer pores et grain.
- Lumière inversée : même direction que source.

## Déroulé pas à pas

1. Confirmer paramètres, ratio 9:16 et référence.
2. Assembler le prompt par variables, identité en priorité.
3. Générer une première image.
4. Contrôler identité, anatomie, composition et finition.
5. Corriger un seul défaut à la fois.
6. Livrer sans filigrane, suite vidéo seulement si demandée.

## Suite vidéo éventuelle

Si [nom] demande une vidéo : partir de cette image, clip
image-vers-vidéo de 5 secondes en 720p (jamais HD, jamais
text-to-video), mouvement doux cohérent avec la scène, aucun
filigrane visible. Ratio 9:16 conservé, ou 9:16 si [nom] le
demande pour un format vertical réseaux.
