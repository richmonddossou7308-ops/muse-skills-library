---
name: lip-sync-quality-evaluation
description: >-
  Use when deciding whether a lip-synced video is good enough to deliver, comparing models A/B, or writing an honest quality report. Not for generating the lip-sync itself, not for replacing user validation on taste choices.
---

# Lip-Sync Quality Evaluation Protocol

Protocole complet d'acceptation : synchro mesurée, bouche lisible, identité, artefacts, audio intact. Évite de livrer sur une impression ou un seul score.

## Quand l'utiliser

- deciding whether a lip-synced video is good enough to deliver, comparing models A/B, or writing an honest quality report.
- Ne pas l'utiliser : generating the lip-sync itself, not for replacing user validation on taste choices.

## Grille d'évaluation en 6 axes

- **Synchro** : offset AV, LSE-C, LSE-D (protocole SyncNet), fermetures bilabiales p/b/m à ±1 image.

- **Lisibilité** : transcription muette par 2-3 lecteurs sur phrases pièges françaises.

- **Identité** : captures début/milieu/fin comparées à la source ; yeux, nez, forme du visage inchangés hors bouche.

- **Artefacts** : double bouche, dents fusionnées, menton coupé, bord de masque, flicker, bouche active pendant silence.

- **Audio** : voix entière non découpée, pas de recompression dégradante, durée identique, niveau sonore conforme à la demande.

- **Livraison** : 720p par défaut, fps constant, aucun filigrane, taille de fichier dans la limite demandée (ex. WhatsApp).

## Comparaison A/B équitable

1. Même plan source, même audio, même durée de test (10-15 s incluant silences et bilabiales).

2. Mêmes réglages de sortie (720p, fps) ; nommer les fichiers sans révéler le modèle aux lecteurs tests si possible.

3. Noter chaque axe séparément ; un modèle peut gagner en netteté et perdre en synchro ou en licence.

4. Intégrer licence et coût (GPU, temps) dans la décision, pas seulement l'image.

5. Conclure par un choix motivé et ses réserves, pas par « meilleur » sans preuves.

## Échantillonnage

- Captures toutes les secondes + frames exactes des p/b/m et des débuts/fins de phrases.

- Lecture à vitesse normale (flicker, naturel) puis image par image (dents, bords).

- Zoom 200 % sur la bouche pour les artefacts, mais juger l'acceptabilité à taille réelle 720p sur téléphone.

## Limites honnêtes

- Aucun score unique ne résume la qualité ; LSE, netteté et identité peuvent diverger.

- Les lecteurs tests familiers de la voix devinent mieux : varier les lecteurs.

- Un test de 5 s ne garantit pas 60 s (dérive, fatigue du tracking) : tester début, milieu, fin.

## Rapport de livraison type

- Modèle + licence + usage permis ; paramètres clés ; scores LSE et offset ; résultat transcription muette.

- Réserves nommées précisément (ex. « dents floues 0:12-0:15 », « flicker léger ») plutôt que « qualité correcte ».

- Fichier livré : durée, résolution, fps, taille, absence de filigrane vérifiée.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU**.
- Protocole humain + SyncNet CPU + captures ffmpeg : tient dans ~2,1 Go dispo si on évite de charger plusieurs modèles à la fois.
- Supérieur à Wav2Lip et faisable ici : DH_live_mini (skill déjà présente, 128 visage, 39 Mflops/frame, MIT, sans entraînement) est le candidat CPU n°1 à tester ; limite Linux : synthèse hors ligne non supportée selon README, démo web oui, logo/autorisation commerciale web à vérifier.
- Ultralight Digital Human (déjà présent) : visage 160 et inférence mobile légère, mais entraînement individuel GPU et licence sans fichier LICENSE.
- MuseTalk 1.5 : supérieur en qualité et MIT commercial, mais GPU 4 Go VRAM documenté et checkpoint ~3,4 Go, donc hors production sur cette VM.
- Wav2Lip reste la baseline doublage vidéo existante faisable CPU, non commerciale, patch 96×96 flou.
- Installer des skills seulement ici : aucun modèle, poids, compte, clé ou paiement sans accord explicite de l'utilisateur.
- Avant toute installation réelle : vérifier espace disque, créer un environnement isolé compatible, tester 5 s français avec bilabiales, mesurer temps et RAM pic.
- Annoncer le délai extrapolé mesuré avant de lancer une durée complète ; ne jamais promettre du temps réel CPU sans mesure.
- Fermer les traitements concurrents pendant un run CPU pour protéger les ~2,1 Go disponibles.
- Si la RAM sature ou le swap démarre : arrêter proprement, réduire batch/résolution, ou changer de candidat.
- Rapport final : candidat retenu, licence, temps mesuré, RAM pic, qualité comparée à Wav2Lip sur mêmes frames.

## Checklist finale avant livraison
- Fichier relu en entier à vitesse normale sur téléphone ou équivalent 720p.
- Début, milieu et fin vérifiés : synchro, identité, artefacts, silences.
- Durée, résolution, fps, taille et absence de filigrane mesurés et rapportés.
- Licence du modèle et usage permis écrits noir sur blanc pour l'utilisateur.
- Réserves restantes nommées précisément, sans minimiser les défauts visibles.
