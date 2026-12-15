---
name: multi-speaker-lip-sync
description: >-
  Use when a video contains several faces and only the actual speaker must be lip-synced, with track selection and turn-taking. Not for crowd scenes where faces are tiny, not for syncing every face to the same voice.
---

# Multi-Speaker Lip-Sync Selection

Les modèles classiques synchronisent un visage à un audio. À plusieurs personnages, le travail est de choisir la bonne piste, au bon moment, et de laisser les autres bouches tranquilles.

## Quand l'utiliser

- a video contains several faces and only the actual speaker must be lip-synced, with track selection and turn-taking.
- Ne pas l'utiliser : crowd scenes where faces are tiny, not for syncing every face to the same voice.

## Principe

- Une piste visage verrouillée par locuteur et par segment de parole ; jamais appliquer la même voix à tous les visages.

- Les auditeurs gardent leur bouche d'origine ; les faire « parler » en silence est l'erreur la plus visible.

- Découpage par tours de parole sur la vidéo, **sans découper la voix** : l'audio reste entier, seuls les masques/zones traitées changent selon le timecode.

## Étapes

1. Détecter et suivre chaque visage (tracking) ; nommer les pistes (personnage A/B) et vérifier les échanges d'identité lors des croisements.

2. Diariser qui parle quand (écoute + repères visuels) ; produire une table timecode → locuteur.

3. Générer le lip-sync par locuteur sur ses segments, avec crop/pads adaptés à sa taille de visage.

4. Composer : ne coller que la zone bouche du locuteur actif, fondu des bords, fond et autres visages intacts.

5. Contrôler les transitions de tour : pas de bouche qui démarre avant la voix ni ne continue après.

## Paramètres et choix

- `--only_center_face` (GFPGAN) ou sélection de piste équivalente quand un seul visage doit être restauré.

- Visage trop petit (<~80 px de large dans le cadre 720p) : synchro illisible ; recadrer le plan ou renoncer pour ce personnage.

- Occlusions croisées (un personnage passe devant l'autre) : suspendre le traitement sur les frames occluses plutôt qu'inventer une bouche.

## Limites honnêtes

- Tracking multi-visages fragile en mouvement rapide ; vérifier les échanges d'identité image par image aux croisements.

- Deux voix qui se chevauchent : aucun modèle classique ne sépare proprement les bouches ; choisir le locuteur dominant et le signaler.

- Coût multiplié par le nombre de locuteurs ; mesurer sur un échange court avant production.

## Critères mesurables

- 100 % des segments : seul le locuteur actif bouge la bouche en rythme ; auditeurs immobiles hors réactions d'origine.

- Transitions alignées à ±1 image avec début/fin de parole.

- Aucun échange d'identité de piste sur les frames échantillonnées.

- Consentement de chaque personne identifiable traitée.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **CPU selon modèle, coût multiplié**.
- Tracking + générations par locuteur : ne retenir que Wav2Lip/DH_live_mini en local, mesurer un échange court avant production.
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
