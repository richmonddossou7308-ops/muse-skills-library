---
name: presenter-eyeline-gaze-direction
description: >-
  Use when directing an avatar presenter's eyeline and gaze: camera contact, looking at product or slides, blinking, head turns and avoiding uncanny stare. Not for generating the avatar or eye-tracking analytics.
version: 1.0.0
---

# Direction regard présentateur avatar

Le regard décide si le présentateur semble s'adresser au spectateur ou réciter dans le vide. Diriger œil, tête et clignements par intention de phrase donne plus de naturel qu'un nouveau modèle.

## Quand l'utiliser / ne pas l'utiliser
Use when directing an avatar presenter's eyeline and gaze: camera contact, looking at product or slides, blinking, head turns and avoiding uncanny stare. Not for generating the avatar or eye-tracking analytics.

## Prérequis réels
- Cadrage et position caméra définis : regard objectif pour l'adresse directe, regard décalé assumé pour l'interview
- Script découpé par intentions : accrocher, expliquer, montrer, conclure
- Produit ou diapositive placés là où le regard doit aller, avant le rendu
- Brique dont on connaît les contrôles : conduite vidéo, retargeting yeux, ou pose fixe assumée

## Méthode
1. Ouvrir et conclure en regard caméra franc pour créer le contact
2. Détourner le regard vers le produit au moment où il est nommé, puis revenir au spectateur
3. Éviter le fixe permanent : micro-déplacements et clignements réguliers mais non métronomiques
4. Tourner légèrement la tête sur les transitions de chapitre plutôt que couper sèchement
5. Vérifier en mobile que les yeux restent lisibles et ne louchent pas sur les raccords
6. Garder la même convention de regard sur toute la série pour la reconnaissance

## Paramètres et réglages qui comptent
- Retargeting yeux dosé séparément des lèvres quand la brique le permet
- Conduite vidéo jouée avec les intentions du script, pas un hochement générique en boucle
- Regard vers le bas seulement pour lire une consigne montrée, jamais pendant l'appel à l'action

## Pièges fréquents
- Yeux qui regardent à côté de l'objectif pendant tout l'appel à l'action
- Clignements absents ou synchronisés comme un métronome
- Regard vers un produit situé de l'autre côté du cadre
- Tête immobile et yeux seuls qui bougent : effet inquiétant

## Critères qualité avant livraison
- Contact caméra net à l'ouverture, à la preuve et à la conclusion
- Regard toujours justifié par ce qui est nommé ou montré
- Aucun strabisme ni dérive sur les raccords de segments

## Limites honnêtes
Toutes les briques ne contrôlent pas le regard finement ; dans ce cas, choisir cadrage et conduite qui rendent la limite invisible plutôt que forcer un réglage absent.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- Conception originale de direction de regard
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
