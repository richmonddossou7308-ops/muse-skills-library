---
name: lip-sync-input-preparation
description: >-
  Use when preparing source video and audio before any lip-sync model: face detection, mouth crop, alignment, fps and 16kHz audio. Not for the generation step itself, not for fixing a fundamentally unusable source (profile, occluded mouth).
---

# Lip-Sync Input Preparation

La moitié des échecs de lip-sync naît avant le modèle : fps variable, visage trop petit, audio sale. Cette préparation vaut pour Wav2Lip, VideoReTalking, DINet et les modèles supérieurs.

## Quand l'utiliser

- preparing source video and audio before any lip-sync model: face detection, mouth crop, alignment, fps and 16kHz audio.
- Ne pas l'utiliser : the generation step itself, not for fixing a fundamentally unusable source (profile, occluded mouth).

## Vidéo source

- 720p par défaut (règle utilisateur), fps **constant** 25 de préférence (défaut Wav2Lip, exigence DINet/OpenFace) ; convertir proprement, ne pas laisser de fps variable de téléphone.

- Visage grand dans le cadre, frontal ou trois-quarts léger, bouche et menton visibles en permanence.

- Éviter : profil, main/micro devant la bouche, contre-jour, changements brutaux d'échelle, coupes au milieu d'une phrase.

- Stabiliser si la caméra tremble ; un visage qui saute casse le tracking et crée des doubles bouches.

- Garder une copie intacte de la source ; travailler sur une copie de préparation nommée explicitement.

## Détection, crop et alignement

- Détecter le visage sur des frames échantillons avant le lancement complet ; vérifier boîte englobante incluant le menton (pads bas).

- Crop bouche : marge suffisante autour des lèvres pour l'ouverture maximale ; trop serré = lèvres coupées sur les voyelles ouvertes.

- Alignement par landmarks quand le modèle l'exige (DINet/OpenFace, IP-LAP) : nombre de frames = nombre de lignes de landmarks.

- Multi-visages : choisir et verrouiller la piste du locuteur (voir multi-speaker-lip-sync) avant génération.

## Audio

- Voix entière, une seule prise continue ; jamais découpée mot à mot pour forcer la synchro.

- Version de travail mono 16 kHz pour les modèles/MFCC SyncNet, tout en gardant l'audio original haute qualité pour le mux final.

- Nettoyer souffle et réverbération excessive sans artefacts ; niveau constant, pas de saturation.

- Silences : les garder naturels ; vérifier que la bouche se repose pendant les pauses franches au contrôle qualité.

- Langue et articulation : phrases françaises test avec bilabiales pour valider avant la longue durée.

## Contrôles avant génération

- Durées vidéo/audio cohérentes ; offset de départ connu (clap ou première syllabe repérée).

- Test 5 s représentatif : début de phrase, bilabiales, silence, mouvement de tête maximal du plan.

- Noter paramètres de préparation (fps, résolution, crop, pads) pour reproduire ou comparer.

## Limites honnêtes

- Aucune préparation ne sauve un profil marqué ou une bouche occluse : changer de plan.

- Upscaler une source floue avant lip-sync n'ajoute pas de vraie texture bouche.

- Audio très réverbéré ou musique sous la voix dégrade la synchro de tous les modèles classiques.

## Critères mesurables

- 100 % des frames échantillonnées : visage détecté, menton inclus, bouche non occluse.

- fps constant vérifié, durée stable, audio 16 kHz de travail + original conservé.

- Test 5 s validé avant lancement complet ; paramètres archivés.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU**.
- ffmpeg/OpenCV léger en 720p 25 fps ; surveiller disque et RAM lors d'extractions PNG longues, préférer segments.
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
