---
name: avatar-quality-evaluation-qa
description: >-
  Use when scoring an avatar presenter before delivery: lip sync, identity stability, artefacts, naturalness, audio, captions and disclosure checks with a pass/fail rubric. Not for generating the avatar or judging only from a single still frame.
version: 1.0.0
---

# Évaluation qualité avatar QA

Juger un présentateur sur une image fixe ne prouve rien : la qualité se mesure en mouvement, en muet, en mobile et sur les silences, avec une grille notée et des défauts bloquants définis avant la livraison.

## Quand l'utiliser / ne pas l'utiliser
Use when scoring an avatar presenter before delivery: lip sync, identity stability, artefacts, naturalness, audio, captions and disclosure checks with a pass/fail rubric. Not for generating the avatar or judging only from a single still frame.

## Prérequis réels
- Échantillon de test fixe réutilisable : phrases avec plosives, chiffres, noms propres, silence, sourire, phrase sérieuse
- Grille notée par critère avec seuils : bloquant, corrigeable, acceptable, plutôt qu'une impression globale
- Lecture en conditions réelles : téléphone, son du téléphone, lumière du jour, sous-titres activés
- Comparaison A/B des briques sur le même script et la même voix, jamais sur des exemples différents
- Journal des défauts par segment et par version pour voir si les corrections régressent ailleurs

## Méthode
1. Regarder d'abord en muet : bouche, regard, gestuelle, artefacts, sans être distrait par la voix
2. Écouter ensuite sans image : naturel, prononciation, prix et noms exacts
3. Contrôler les silences : bouche fermée, pas de mouvement parasite, respiration crédible
4. Zoomer sur dents, yeux, oreilles, mains et bords du visage sur les images clés
5. Vérifier identité du début à la fin, tenue et fond constants, aucun membre surnuméraire
6. Valider sous-titres, divulgation, consentement et exactitude commerciale avant de déclarer livrable

## Paramètres et réglages qui comptent
- Synchro : décalage perçu sur les plosives et fermeture sur p, b, m
- Naturel : clignements, micro-mouvements, expressions accordées au sens
- Technique : résolution 720p propre, débit sans bouillie sur le visage, audio nivelé sans saturation

## Pièges fréquents
- Valider sur la miniature ou la première image seulement
- Excuser un défaut bloquant parce que le rendu a coûté cher en GPU
- Changer de voix et de brique en même temps puis attribuer le progrès au hasard
- Oublier le contrôle commercial : prix faux dans une belle vidéo reste une faute

## Critères qualité avant livraison
- Aucun défaut bloquant : identité, bouche au silence, mains, prix, divulgation
- Score par critère archivé avec la version livrée
- Test muet et test audio réussis séparément

## Limites honnêtes
La grille ne rend pas un mauvais modèle bon ; elle sert à choisir la brique, refaire le segment fautif et prouver la livraison au client.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- Conception originale de contrôle qualité présentateur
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
