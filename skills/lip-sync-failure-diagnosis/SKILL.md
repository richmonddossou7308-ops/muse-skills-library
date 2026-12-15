---
name: lip-sync-failure-diagnosis
description: >-
  Use when a lip-sync run crashes, produces no face, misaligns frames, runs out of memory or yields unusable output and the cause must be isolated. Not for quality tuning of a working pipeline, not for bypassing license or consent blocks.
---

# Lip-Sync Failure Diagnosis

Arbre de diagnostic des échecs classiques : environnement, poids, détection, alignement, mémoire. Isoler avant de réinstaller au hasard.

## Quand l'utiliser

- a lip-sync run crashes, produces no face, misaligns frames, runs out of memory or yields unusable output and the cause must be isolated.
- Ne pas l'utiliser : quality tuning of a working pipeline, not for bypassing license or consent blocks.

## Échecs d'installation/environnement

- Stacks anciens épinglés (VideoReTalking torch 1.9 cu111 Python 3.8 ; IP-LAP torch 1.10 Python 3.7.13 ; Diff2Lip Python 3.9 ffmpeg 5.0.1) : environnement isolé par modèle, jamais l'environnement principal.

- Erreur CUDA alors qu'on est en CPU : vérifier que le script ne force pas `cuda()` ; certains dépôts supposent un GPU sans option CPU propre.

- Poids absents ou au mauvais endroit (`checkpoints/`, `test/checkpoints/`) : vérifier chemins exacts du README avant de déboguer le code.

- Poids téléchargés hors GitHub sans checksum : source douteuse = ne pas exécuter, retélécharger depuis le lien officiel.

## Échecs de détection/alignement

- Aucun visage détecté : visage trop petit, profil, occlusion, contre-jour → recadrer plus serré, changer de plan, tester une frame seule.

- « video frames are misaligned with detected landmarks » (DINet) : CSV OpenFace ne correspond pas à la vidéo (fps, fichier de tracking confondu avec la source) → régénérer sur le fichier exact en 25 fps.

- Double bouche : `--nosmooth` Wav2Lip, stabilisation, pads.

- Bouche décalée dans le temps : offset constant → mesurer via SyncNet et corriger l'alignement audio/vidéo, sans découper la voix.

## Échecs mémoire/performance

- OOM GPU : baisser batch détection/génération ; Wav2Lip divise déjà le batch de détection automatiquement, puis exige `--resize_factor` si l'image reste trop grande.

- RAM VM saturée : réduire résolution à 720p, traiter par segments, fermer les autres processus.

- Lenteur extrême : mesurer 5 s, vérifier threads, renoncer proprement aux modèles diffusion sur CPU plutôt que laisser tourner des heures.

## Méthode

1. Reproduire sur le plus petit cas : 5 s, un visage frontal, audio propre.

2. Lire la première erreur réelle, pas la cascade qui suit ; noter commande exacte et versions.

3. Changer une variable à la fois ; consigner ce qui a été écarté.

4. Si le blocage est licence/consentement, arrêter : ce n'est pas un bug à contourner.

5. Rapporter cause, correctif et réserve restante honnêtement.

## Critères de sortie

- Test 5 s passe de bout en bout avec les paramètres notés.

- Cause identifiée et reproductible, pas « ça remarche sans savoir pourquoi ».

- Délai de production mesuré avant relance complète.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU**.
- Diagnostic léger ; ne pas réinstaller de gros poids sur la VM sans accord ni plan RAM.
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
