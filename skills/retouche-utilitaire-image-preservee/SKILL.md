---
name: retouche-utilitaire-image-preservee
description: "Use when: générer ou préparer retouche utilitaire remplacer tenue effacer personnes arrière-plan nettoyer miroir selfie peau naturelle préserver identité. Not for: prompt brut recopié, identité/marque/texte inventés, ni personne réelle sans consentement."
---

# Retouche utilitaire image préservée

Skill famille originale paramétrée, réécrite depuis un inventaire de prompts (jamais copie mot à mot).
Entrées sources inventoriées : IDs 452, 458, 579, 588 de la chaîne suivie ; variantes fusionnées ici, doublons écartés au journal de transformation.

## Quand l'utiliser

- Demande : retouche utilitaire remplacer tenue effacer personnes arrière-plan nettoyer miroir selfie peau naturelle préserver identité.
- Image d'abord ; suite vidéo seulement si demandée (image-vers-vidéo, clips 5 s, 720p, aucun filigrane).

## Variantes fusionnées

1. Remplacement tenue/accessoires depuis référence : identité, pose, corps et fond inchangés, tissu/plis/ombres réalistes.
2. Effacer les personnes d'arrière-plan : sujet, architecture, textures, lumière et ombres préservés, inpainting raccord.
3. Nettoyer un miroir de selfie : saletés et traces retirées, sujet/pose/lumière/fond strictement préservés.
4. Retouche peau éditoriale : imperfections retirées, pores naturels gardés, teint d'origine préservé, aucun effet plastique.

## Paramètres à fixer avant génération

- `opération choisie` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `éléments à préserver` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `intensité` : valeur du jour fournie par [nom], jamais figée depuis la source.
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

- Ne jamais modifier l'identité ni créer de fausse preuve ; signaler toute retouche substantielle.

## Contrôle qualité

- Identité reconnaissable et non fusionnée entre sujets.
- Mains, doigts, bijoux, drapés et accessoires cohérents.
- Texte exact, unique et lisible ; aucun texte parasite.
- Ratio et cadrage conformes à la variante ; aucun élément coupé par erreur.
- Si un contrôle échoue : corriger, régénérer, revérifier avant de présenter.
