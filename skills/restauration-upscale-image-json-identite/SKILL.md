---
name: restauration-upscale-image-json-identite
description: "Use when: générer ou préparer restaurer, agrandir ou upscaler une image fournie en gardant identité et composition, paramètres JSON positifs/négatifs. Not for: prompt brut recopié, identité/marque/texte inventés, ni personne réelle sans consentement."
---

# Restauration et upscale d'image en JSON, identité préservée

Skill famille originale paramétrée, réécrite depuis un inventaire de prompts (jamais copie mot à mot).
Entrées sources inventoriées : IDs ~3 de la chaîne suivie ; variantes fusionnées ici, doublons écartés au journal de transformation.

## Quand l'utiliser

- Demande : restaurer, agrandir ou upscaler une image fournie en gardant identité et composition, paramètres JSON positifs/négatifs.
- Image d'abord ; suite vidéo seulement si demandée (image-vers-vidéo, clips 5 s, 720p, aucun filigrane).

## Variantes fusionnées

1. Restauration fidèle : défauts corrigés, aucune retouche d'identité, composition inchangée.
2. Upscale propre : netteté et texture renforcées sans inventer de détails de visage.
3. Variante douce : denoising bas pour photos déjà propres, grain d'origine conservé.

## Paramètres à fixer avant génération

- `outil/modèle` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `steps` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `cfg` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `denoising` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `upscaler` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `ratio de sortie` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `personne(s)` : référence propre de chaque sujet, identité, âge réel et traits préservés.
- `ratio` : celui de la variante choisie, sauf demande contraire explicite.
- `texte` : exact fourni, une seule fois, lisible ; composé hors génération si le générateur le déforme.

## Procédure

1. Choisir la variante la plus proche de la demande ; combiner deux variantes seulement si [nom] le demande.
2. Remplacer chaque paramètre par la valeur du jour ; signaler tout paramètre manquant au lieu d'inventer.
3. Écrire le prompt de génération en mots propres : sujet, pose, décor, lumière, optique, étalonnage, ratio.
4. Générer, puis contrôler image par image : identité, mains, anatomie, textes, ratio, absence de filigrane.
5. Corriger et régénérer toute image défectueuse avant présentation ; donner un lien direct téléchargeable.

## Règles durables

- Paramétrés, jamais figés : noms, marques, franchises, célébrités, équipes, cultures, fêtes, tenues, couvre-chef, âge, texte, lieu.
- Présentation genrée et couvre-chef selon le choix de l'utilisateur, jamais verrouillés par une source.
- Adultes par défaut si l'âge est ambigu ; peau texturée réaliste, pas de lissage plastique.
- Aucun filigrane, aucun logo ou tag promotionnel de source repris.
- Jamais inventer prix, contact, date, nom ou disponibilité.

## Réserve d'admission

- Ne jamais « améliorer » un visage vers une autre personne ; signaler si la source est trop dégradée pour une restauration honnête.

## Contrôle qualité

- Identité reconnaissable et non fusionnée entre sujets.
- Mains, doigts, bijoux, drapés et accessoires cohérents.
- Texte exact, unique et lisible ; aucun texte parasite.
- Ratio et cadrage conformes à la variante ; aucun élément coupé par erreur.
- Si un contrôle échoue : corriger, régénérer, revérifier avant de présenter.

## Variantes lot 2 (IDs 331)

Composition identique à cette famille : variantes fusionnées ici plutôt qu'un doublon créé.

1. Amélioration portrait identité/fond/expression strictement préservés, rendu appareil/objectif haut de gamme générique paramétré, lumière cinématographique directionnelle, peau naturelle, grain léger.
