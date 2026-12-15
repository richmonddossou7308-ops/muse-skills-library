---
name: minimax-h3-cpu-gate
description: Use when deciding if MiniMax H3 local weights can run on a given machine, especially CPU-only or low-RAM PCs, before downloading tens of GB. Not for ComfyUI workflow wiring on a real GPU or hosted generation.
---

# MiniMax H3 local — porte de faisabilité matérielle

## Quand utiliser
- Use when: « installe MiniMax H3 sur ce PC » ou avant tout
  téléchargement de poids H3.
- Use when: chiffrer le GPU/RAM/disque réellement nécessaires.
- Not for: câblage ComfyUI sur GPU adapté (minimax-h3-video),
  génération hébergée gratuite (minimax-h3-free-hosted).

## Chiffres de référence (vérifiés 12 déc. 2026)
- Modèle : transformer dense 33B + encodeur texte Qwen3-VL-32B +
  VAE vidéo et audio. Sortie locale 768p, 4-15 s, 24 fps, stéréo 32 kHz.
- Checkpoint officiel unique (FL2VA, BF16) : ~144 Go sur disque ;
  dépôt complet ~498 Go (deux checkpoints, deux formats).
  Guide officiel MiniMax : ~108 Go de poids pour la recette SGLang,
  référence 8x NVIDIA B200 ; exemple modèle 4 GPU sans modèle nommé ;
  benchmark amont 4x H200 = 75,1 s pour un clip 5 s 1344x768.
- Plus petit jeu Comfy-Org quantifié (INT8 pruned + encodeur NVFP4 +
  VAE) : ~42,5 Go de fichiers (20,97 + 15,69 + 5,21 + 0,61 ; ~40 Go avec VAE vidéo INT8).
  Même les GGUF communautaires agressifs restent ~23-27,5 Go au total.
- MiniMax ne publie aucun minimum VRAM pour ComfyUI. Pratique mesurée :
  24 Go VRAM confortable ; 12-16 Go avec offload et résolution réduite ;
  8 Go seulement avec INT8 + LoRA turbo + clips courts + beaucoup de
  RAM système (32 Go) pour l'offload, minutes par clip.

## Verdict machine sans GPU, 7,8 Go RAM, 4 cœurs partagés
Impossible, pas seulement lent :
1. Mémoire : le plus petit jeu de poids (~42,5 Go, ou ~23 Go en GGUF
   extrême communautaire) dépasse 3 à 5 fois la RAM totale (7,8 Go,
   ~0,6-2 Go libres). Échec au chargement, avant tout calcul.
2. Calcul : les noyaux INT8 ConvRot visent CUDA ; sans GPU, un
   transformer 33B en diffusion vidéo+audio sur 4 cœurs partagés
   prendrait des jours par clip même si la mémoire suffisait.
3. Ne pas télécharger : 40 à 144 Go pour un échec certain. Le dire
   avant, avec les chiffres, et proposer la voie hébergée gratuite.

## Procédure
1. Mesurer la machine : GPU et VRAM, RAM totale/libre, cœurs, disque.
2. Comparer au plus petit jeu de poids et à la RAM d'offload, pas au
   seul fichier du transformer.
3. Si VRAM < 8 Go ou RAM < 32 Go ou aucun GPU NVIDIA : verdict non,
   chiffré, sans téléchargement d'essai.
4. Si GPU adapté : vérifier d'abord la licence et le territoire
   (minimax-h3-license-check), puis ComfyUI 0.30+ templates natifs
   T2V/I2V/R2V, fichiers Comfy-Org INT8, LoRA turbo 4-8 pas.
5. Configuration d'achat raisonnable à recommander : GPU 16 Go VRAM
   minimum (24 Go confortable), 32 Go RAM (48 Go si offload lourd),
   SSD rapide avec 60-150 Go libres selon checkpoints gardés.
6. Toujours proposer l'alternative immédiate : H3 hébergé gratuit
   sans filigrane (LoreMotion 720p/5 s, Movoa 480p/4 s), en datant
   les limites et en revérifiant le jour même.

## Pièges
- Confondre taille du transformer quantifié et mémoire totale du
  pipeline : encodeur 32B et VAE comptent autant.
- Croire qu'un GGUF « tient » parce qu'un fichier tient : additionner
  tous les composants plus l'espace de travail.
- Promettre du 2K local : le 2K officiel passe par H3-Regenerate-2K,
  non publié ; local = 768p natif.
