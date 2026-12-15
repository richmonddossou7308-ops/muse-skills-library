---
name: syncnet-lse-evaluation
description: >-
  Use when measuring lip-sync quality objectively with SyncNet LSE-C, LSE-D and AV offset on a finished video. Not for judging visual beauty, identity or teeth, not as sole acceptance criterion, not on cartoon faces SyncNet was not trained for.
---

# SyncNet LSE-C LSE-D Evaluation

SyncNet (Chung & Zisserman, 2016), formalisé par Wav2Lip, compare embeddings audio et bouche : il donne un offset en images, une confiance LSE-C et une distance LSE-D comparables entre modèles.

## Quand l'utiliser

- measuring lip-sync quality objectively with SyncNet LSE-C, LSE-D and AV offset on a finished video.
- Ne pas l'utiliser : judging visual beauty, identity or teeth, not as sole acceptance criterion, not on cartoon faces SyncNet was not trained for.

## Définitions exactes

- **LSE-D** (distance) : distance moyenne minimale entre embeddings audio et visuels sur la fenêtre d'offsets testée ; **plus bas = meilleure synchro**.

- **LSE-C** (confiance) : médiane des distances moyennes moins la distance minimale ; **plus haut = synchro plus nette** par rapport aux mauvais offsets.

- **AV offset** : décalage en images où la correspondance est la meilleure ; 0 = bouche et phonème alignés, non nul = avance/retard constant corrigeable.

- Fenêtre classique vshift=15 (offsets ±15 images) ; entrée type : 5 frames visage consécutives et MFCC audio 16 kHz.

## Protocole de mesure reproductible

1. Même vidéo de test, même audio, même crop visage pour tous les modèles comparés ; noter fps (25 recommandé).

2. Mesurer aussi la vidéo source non synchronisée et un contrôle négatif (audio silence ou décalé) : les scores doivent se dégrader, sinon le protocole est cassé.

3. Rapporter offset, LSE-C, LSE-D ensemble ; un LSE-D bas avec offset de 4 images reste un défaut visible.

4. Découper en tranches de 5 s sur les longues vidéos pour détecter une dérive d'offset au fil du temps.

5. Archiver commande, version des poids SyncNet et paramètres avec les scores.

## Prérequis et licence

- Implémentations d'évaluation dans les dépôts Wav2Lip (dossier evaluation) et ports ultérieurs ; vérifier la licence de l'implémentation et des poids utilisés avant usage commercial.

- CPU suffisant pour l'évaluation (petit réseau), contrairement à la génération diffusion.

- Détection/tracking de visage requis en amont : un mauvais crop fausse tout le score.

## Limites honnêtes et pièges

- Un modèle entraîné contre un discriminateur SyncNet peut scorer mieux que du réel : LSE élevé ne prouve pas le naturel.

- Corrélation imparfaite avec la préférence humaine (signalé dans la littérature d'évaluation) : toujours croiser avec contrôle visuel.

- Visages dessinés/3D, profil, bouche occluse : scores non interprétables.

- Comparer des LSE entre protocoles différents (crop, fps, poids) est invalide.

## Critères d'acceptation proposés

- Offset 0 ou ±1 image maximum après correction éventuelle.

- LSE-C en hausse nette et LSE-D en baisse nette vs source non synchronisée et vs contrôle négatif.

- Pas de dérive d'offset entre première et dernière tranche de 5 s.

- Contrôle visuel bilabiales concordant ; en cas de désaccord, croire les yeux et investiguer le crop.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU**.
- Petit réseau d'évaluation : CPU suffisant, RAM modeste si crop visage raisonnable et tranches de 5 s. C'est l'outil de mesure à faire tourner localement pour comparer les candidats.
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
