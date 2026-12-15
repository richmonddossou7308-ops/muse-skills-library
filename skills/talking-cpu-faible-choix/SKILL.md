---
name: talking-cpu-faible-choix
description: >-
  Use when choosing a talking-character model that can actually run on this weak CPU machine (4 shared cores, 7.8 GB RAM, about 2.1 GB available, no GPU): honest ranking of DH_live_mini, Ultralight Digital Human, SadTalker, LivePortrait and Wav2Lip, and why Hallo, Sonic, InfiniteTalk and EchoMimic are GPU-only here. Not for running a named model or GPU production. Real people only with documented consent.
---

# Talking CPU Faible Choix


## Machine de référence (mesurée, pas supposée)

4 cœurs partagés, 7,8 Go de RAM totale, environ 2,1 Go
  disponibles au moment de la mesure, aucun GPU, petit swap.
- Conséquence : tout modèle exigeant CUDA/NVIDIA est éliminé
  d'office, quelle que soit sa qualité.
- Le budget réel est la RAM disponible, pas la RAM totale :
  un processus qui veut plusieurs Go libres échouera ou
  swappera.
- Tester toujours sur 3 à 5 secondes et mesurer temps et RAM
  avant de lancer un épisode.

## Classement honnête sur ce CPU

1. DH_live_mini : seul candidat conçu pour cela. README
  officiel kleinlee/DH_live : support CPU ajouté le
  2025-03-11, inférence web sans GPU temps réel sur mobile,
  39 Mflops par frame, visage 128, ressources web
  compressibles environ 3 Mo, sans entraînement individuel.
- DH_live_mini limites : qualité 2D, visage 128 donc bouche
  petite en 720p vertical ; MIT selon README mais
  application commerciale web/avatar soumise à autorisation
  logo/licence via matesx.com, à vérifier avant vente.
2. Ultralight Digital Human : inférence légère temps réel
  mobile annoncée, visage 160, 1100 Mflops/frame selon le
  comparatif du README DH_live ; mais entraînement
  individuel sur 3 à 5 minutes de vidéo avec NVIDIA CUDA,
  donc entraînement impossible ici, inférence seulement
  après entraînement ailleurs.
- Ultralight licence : badge Apache-2 dans le README mais
  aucun fichier LICENSE relevé dans le dépôt
  anliyuan/Ultralight-Digital-Human ; ne pas utiliser
  commercialement sans clarification écrite.
3. Wav2Lip : CPU faisable car patch bouche 96x96 petit, mais
  vidéo source exigée, bouche seule floue en 720p, et
  licence non commerciale stricte (entraîné sur LRS2).
  Brouillon personnel uniquement, pas une livraison client.
4. SadTalker : photo + audio, modèles visage 256/512,
  Apache-2.0 sauf composants tiers ; mais pile Python 3.8
  ancienne, GPU/VRAM non indiqués dans le README officiel,
  CPU non documenté comme voie pratique, testé lent sur Mac
  M1. À essayer en 256 sans enhancer, sans promesse de
  vitesse.
5. LivePortrait : pas un modèle audio ; conduite par vidéo,
  GPU NVIDIA recommandé, CPU pur non documenté dans le
  README, environ 20x plus lent sur Apple Silicon qu'une RTX
  4090 selon le README. Non faisable comme voie parlante
  ici.
- Duix/Duix-Avatar : écarté, GPU NVIDIA obligatoire, RTX
  4070 et 32 Go de RAM recommandés selon la skill installée,
  licence custom. Le duix.ai du comparatif DH_live (1200
  Mflops, visage 160, entraînement individuel) est le
  service mobile, pas l'outil local.

## Preuve que les modèles qualité sont GPU

- Sonic : README officiel jixiaozhong/Sonic, GPU NVIDIA CUDA
  requis, testé sur un seul GPU 32 Go, licence non
  commerciale, commercial via API Tencent Cloud.
- EchoMimicV3-Flash : environ 12 Go de VRAM documentés,
  jusqu'à 768x768, Apache-2.0 ; 12 Go de VRAM n'existent pas
  sur cette machine.
- InfiniteTalk et MultiTalk : base Wan2.1 14B, Apache-2.0,
  480p/720p ; poids de classe 14B incompatibles avec 2,1 Go
  de RAM disponible sans GPU.
- Hallo2 : photo carrée + WAV, MIT rapporté, auteurs sur
  A100, aucun minimum CPU documenté ; Hallo3 est un
  transformer vidéo diffusion. Aucune voie CPU officielle.
- HunyuanVideo-Avatar : 24 Go de VRAM minimum officiel, 96
  Go recommandé. FantasyTalking, Memo, OmniAvatar :
  diffusion sur base vidéo type Wan, aucune voie CPU
  officielle connue, chiffres non indiqués donc non promis.

## Verdict pratique

- Meilleur que Wav2Lip sur ce CPU, au sens faisable et
  utilisable : DH_live_mini d'abord, car temps réel sans
  GPU, sans entraînement, et bouche pilotée par l'audio sur
  avatar préparé.
- Si un modèle Ultralight déjà entraîné ailleurs existe pour
  le personnage, son inférence légère peut dépasser
  DH_live_mini en résolution visage (160 contre 128), sous
  réserve licence.
- SadTalker 256 sans GFPGAN est le seul essai photo+audio
  direct à tenter ici, en acceptant lenteur et qualité 2023
  ; mesurer avant de promettre.
- Pour la qualité Hedra/AKOOL expressive : cette machine ne
  suffit pas. Voies honnêtes : GPU loué à la session, API
  hébergée sans filigrane vérifiée, ou clips image-to-video
  d'un outil déjà disponible.
- Ne jamais présenter un rendu GPU hébergé comme calculé
  localement, ni un plan gratuit filigrané comme sans
  filigrane.

## Protocole de test sur la machine

1. Même extrait français de 5 secondes avec bilabiales p, b,
  m pour chaque candidat faisable.
2. Mesurer temps mur, RAM pic et fps réel ; noter la charge
  des autres processus, les cœurs sont partagés.
3. Juger bouche, dents, identité et flicker à taille
  téléphone en 720p composé.
4. Vérifier licence et consentement avant tout usage
  commercial, même si le test technique réussit.
5. Consigner le résultat dans la fiche personnage : modèle
  retenu, réglages, temps mesuré par seconde de vidéo.

## Pièges

- Confondre Mflops par frame et vitesse réelle sur 4 cœurs
  partagés : seul le test mesuré compte.
- Lancer un entraînement Ultralight ou Duix ici : CUDA
  exigé, échec garanti.
- Installer poids et dépendances sans accord explicite : ce
  skill classe, il n'installe rien.
- Oublier que 2,1 Go disponibles fluctuent selon les autres
  tâches de la machine.

## Critères de sortie

- Choix écrit avec faisabilité CPU prouvée par doc
  officielle ou mesure, licence et limites annoncées sans
  chiffre inventé ; non indiqué quand la doc ne dit rien.
