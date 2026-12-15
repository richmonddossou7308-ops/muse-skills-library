---
name: presenter-scene-greenscreen-compositing
description: >-
  Use when compositing a presenter avatar into a scene: green screen or alpha, framing, lighting match, shadows, background choice and safe zones. Not for generating the avatar performance itself.
version: 1.0.0
---

# Scène présentateur fond vert incrustation

Un présentateur crédible tient à la scène : fond cohérent avec la lumière du visage, échelle correcte, ombre de contact, et cadrage qui laisse respirer le texte. L'incrustation se prépare avant le rendu, pas en rattrapage.

## Quand l'utiliser / ne pas l'utiliser
Use when compositing a presenter avatar into a scene: green screen or alpha, framing, lighting match, shadows, background choice and safe zones. Not for generating the avatar performance itself.

## Prérequis réels
- Source présentateur propre : fond uni ou alpha si la brique le fournit, sinon détourage testé sur cheveux et épaules
- Fond de scène aux droits vérifiés, résolution au moins égale au cadre final 720p
- Lumière du fond compatible avec celle du visage : direction, température, contraste
- Charte de cadrage par format : 16:9 formation, 9:16 social, médaillon diapositive
- Texte et produit placés hors de la silhouette du présentateur

## Méthode
1. Choisir le fond selon le propos : bureau sobre formation, boutique ou atelier marketing, jamais décor qui contredit le message
2. Poser le présentateur à échelle humaine par rapport au mobilier et aux portes du fond
3. Ajouter ombre douce de contact et léger flou de profondeur si le fond est photographique
4. Égaliser netteté et grain entre visage généré et fond, éviter le visage trop lisse sur fond très détaillé
5. Vérifier les bords en mouvement : cheveux, oreilles, épaules, mains
6. Exporter une image de contrôle par scène avant de rendre la série complète

## Paramètres et réglages qui comptent
- Fond vert : éclairage uniforme, distance sujet-fond pour éviter les reflets verts sur la peau
- Chroma : doser la suppression de frange, protéger les tons de peau et les vêtements verts
- Médaillon : bordure discrète, fond légèrement assombri derrière pour la lisibilité

## Pièges fréquents
- Présentateur géant devant une porte miniature : échelle fausse immédiatement visible
- Lumière du visage à gauche, ombres du fond à droite
- Halo vert ou bord découpé aux ciseaux sur les cheveux
- Fond animé chargé qui vole l'attention au propos

## Critères qualité avant livraison
- Bords invisibles en lecture normale, échelle et lumière cohérentes
- Texte et produit jamais masqués par le présentateur
- Scène reconnaissable d'un épisode à l'autre

## Limites honnêtes
Un fond simple et propre bat un décor spectaculaire incohérent, surtout en 720p mobile. Ne pas utiliser un lieu réel identifiable pour faire croire à une présence sur place.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- Conception originale de composition ; briques avatar voir skills dédiées
- Revérifier licence, prix et règles de plateforme à la source officielle avant un usage commercial, car ils évoluent.

## Checklist de livraison
- [ ] Script approuvé et versionné, faits et prix revérifiés sur la source
- [ ] Consentement image et voix en vigueur pour ce canal et ce propos
- [ ] Test court validé avant production complète, défauts bloquants absents
- [ ] Export 720p sans filigrane, son nivelé, sous-titres relus en mobile
- [ ] Divulgation IA activée sur chaque plateforme de diffusion
- [ ] Archive complète : script, voix, réglages, version, date, relecteur
- [ ] Procédure de correction ou retrait connue de la personne qui publie

## Décisions à trancher avant de produire
- Format principal : 9:16 social, 16:9 formation, ou déclinaison des deux dès le cadrage
- Personnage : personnel consenti, stock licencié, ou fictif assumé comme tel
- Niveau de réalisme visé et divulgation correspondante, sans zone grise
- Budget réel : GPU local, cloud, crédits hébergés, ou réponses pré-rendues
- Qui valide le contenu métier, qui valide la conformité, qui publie
- Durée de vie prévue de la vidéo et facilité de correction d'un segment

## Exemple d'application
- Cas type : série courte pour une boutique ou un centre de formation au Bénin, public mobile francophone.
- Commencer par un épisode test complet plutôt qu'une série entière non validée.
- Mesurer le retour réel du public visé, puis ajuster accroche, rythme et cadrage.
- Garder personnage, voix et scène constants pour construire la reconnaissance.
- Documenter ce qui a marché dans la fiche de série pour l'épisode suivant.
