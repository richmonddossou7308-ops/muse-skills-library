---
name: portrait-mariage-exterieur-classique
description: "Use when: générer ou préparer portrait mariage extérieur smoking et robe dentelle voile bouquet, architecture floue. Not for: prompt brut recopié, identité/marque/texte inventés, ni personne réelle sans consentement."
---

# Portrait mariage extérieur classique

Skill famille originale paramétrée, réécrite depuis un inventaire de prompts (jamais copie mot à mot).
Entrées sources inventoriées : IDs 16 de la chaîne suivie ; variantes fusionnées ici, doublons écartés au journal de transformation.

## Quand l'utiliser

- Demande : portrait mariage extérieur smoking et robe dentelle voile bouquet, architecture floue.
- Image d'abord ; suite vidéo seulement si demandée (image-vers-vidéo, clips 5 s, 720p, aucun filigrane).

## Variantes fusionnées

1. Plein cadre extérieur, bouquet de fleurs claires, architecture floue en arrière-plan, 85 mm f/1.8.
2. Variante rapprochée : regards l'un vers l'autre, voile et bouquet nets, fond crémeux.

## Paramètres à fixer avant génération

- `tenues` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `bouquet` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `lieu` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `culture/tenue traditionnelle si demandée` : valeur du jour fournie par [nom], jamais figée depuis la source.
- `ratio` : valeur du jour fournie par [nom], jamais figée depuis la source.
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

- Adultes consentants ; traits de référence non figés vers un modèle, culture et couvre-chef selon choix utilisateur.

## Contrôle qualité

- Identité reconnaissable et non fusionnée entre sujets.
- Mains, doigts, bijoux, drapés et accessoires cohérents.
- Texte exact, unique et lisible ; aucun texte parasite.
- Ratio et cadrage conformes à la variante ; aucun élément coupé par erreur.
- Si un contrôle échoue : corriger, régénérer, revérifier avant de présenter.
