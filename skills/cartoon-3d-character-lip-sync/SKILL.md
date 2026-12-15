---
name: cartoon-3d-character-lip-sync
description: >-
  Use when lip-syncing animated series characters, 2D cartoon or 3D/Pixar-style faces where human-trained models may fail. Not for photoreal human dubbing, not for applying face restoration that humanizes the character.
---

# Cartoon and 3D Character Lip-Sync

Les séries animées de l'utilisateur (personnages 3D style Pixar, drames IA) ne sont pas des visages humains : détecteurs et modèles entraînés sur LRS2 peuvent échouer ou déformer le style. Choisir la voie selon le personnage.

## Quand l'utiliser

- lip-syncing animated series characters, 2D cartoon or 3D/Pixar-style faces where human-trained models may fail.
- Ne pas l'utiliser : photoreal human dubbing, not for applying face restoration that humanizes the character.

## Pourquoi les modèles classiques coincent

- Détecteurs type S3FD et landmarks humains peuvent ne pas trouver un visage cartoon, ou trouver une boîte fausse.

- Patch 96×96 humain repeint sur une bouche stylisée : dents humaines, lèvres réalistes, rupture de style immédiate.

- Restauration GFPGAN/CodeFormer : à proscrire par défaut, elle « humanise » peau et dents du personnage.

- SyncNet LSE non interprétable sur visage dessiné : évaluer à l'œil et en transcription muette.

## Voies selon le personnage

- **Personnage 3D avec rig/blendshapes** : piloter les visèmes (formes de bouche) depuis l'audio ou les phonèmes ; synchro exacte et style intact, c'est la voie propre.

- **Personnage 2D** : bibliothèque de bouches (visèmes) dessinées dans le style, commutées selon phonèmes/énergie audio, avec interpolation courte pour éviter le clignotement.

- **Personnage IA vidéo sans rig** : générer les clips avec dialogue inclus dans le prompt image-to-video (règle série de l'utilisateur), plutôt que repeindre après coup.

- **Test Wav2Lip quand même** : seulement si le visage est quasi humain, frontal et grand ; valider sur 5 s que le style survit avant tout engagement.

## Visèmes et timing

- Minimum utile : repos, bilabiale fermée (p/b/m), voyelle ouverte, voyelle arrondie (o/u), dents serrées (s/z), large sourire (i).

- Fermeture bilabiale exactement sur le son, ouverture légèrement anticipée d'1 image paraît naturelle ; retard visible dès 2 images à 25 fps.

- Silences : retour au repos, pas de bouche entrouverte figée.

- Voix entière conservée ; les visèmes suivent la voix, jamais l'inverse.

## Pièges spécifiques séries

- Cohérence personnage : même bouche, mêmes dents, même couleur de lèvres d'un épisode à l'autre ; archiver la bibliothèque de visèmes.

- Personnage de profil ou petit dans le cadre : la bouche devient illisible, privilégier plans rapprochés pour les répliques clés.

- Ne pas appliquer de restauration visage humaine sur un rendu stylisé.

## Critères mesurables

- Bilabiales fermées à ±1 image ; transcription muette réussie sur phrases tests.

- Style intact : aucun élément photoréaliste introduit dans la bouche.

- Cohérence inter-épisodes vérifiée sur captures comparées.

- 720p vertical par défaut pour les reels, aucun filigrane.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU en visèmes**.
- Bibliothèque de visèmes 2D/3D pilotée par audio : très léger CPU. Wav2Lip cartoon seulement en test court, style en danger.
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
