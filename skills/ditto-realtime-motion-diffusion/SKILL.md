---
name: ditto-realtime-motion-diffusion
description: >-
  Use when building a controllable realtime talking head from one photo plus audio, streaming or offline, on NVIDIA Ampere or newer with TensorRT. Not for CPU or old GPUs without conversion work, and VRAM minimum is not stated in the official README. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# Ditto — temps réel, diffusion d'espace de mouvement

## Ce que c'est
Ditto (Ant Group, ACM MM 2025) : diffusion dans l'espace de mouvement pour tête parlante temps réel contrôlable, rendu type LivePortrait. Dépôt : antgroup/ditto-talkinghead sur GitHub, poids https://huggingface.co/digital-avatar/ditto-talkinghead
Versions TensorRT, ONNX et PyTorch selon le README.

## Supériorité concrète vs Wav2Lip
- Photo + audio vers performance complète (bouche, expression, tête) en flux temps réel, contre bouche seule hors ligne sur vidéo existante.
- Contrôlable et pensé streaming : adapté assistant vocal, présentateur interactif.
- Rendu par déformation d'apparence : identité mieux tenue que la diffusion pixel.
- Résolution et VRAM minimales : non indiquées dans le README officiel lu ; ne pas inventer, mesurer sur la carte cible.

## Prérequis réels
- Environnement testé par les auteurs : CentOS 7.2, GPU A100, Python 3.10, TensorRT 8.6.1.
- Modèles TensorRT fournis pour Ampere et plus récent (`checkpoints/ditto_trt_Ampere_Plus/`) ; carte plus ancienne : convertir depuis ONNX avec le script fourni.
- Checkpoints depuis HuggingFace `digital-avatar/ditto-talkinghead`.
- Licence : Apache-2.0 pour le dépôt ; vérifier les poids et composants tiers avant commercial.
- CPU : non documenté ; considérer NVIDIA obligatoire pour le temps réel.

## Étapes
1. Consentement documenté ; portrait frontal net, audio propre.
2. Créer l'environnement Python 3.10, installer TensorRT 8.6.1 selon le README, télécharger les checkpoints.
3. Choisir la voie : TensorRT si Ampere+, sinon conversion ONNX ou PyTorch.
4. Lancer l'inférence hors ligne du README sur un extrait de 5 s, mesurer latence et VRAM réelles sur la machine.
5. Pour du streaming, brancher la configuration en ligne avec features HuBERT en flux selon le README.
6. Exporter les clips en 720p sans filigrane, ou servir le flux avec divulgation IA.

## Paramètres réels (README officiel)
- Chemins checkpoints TensorRT Ampere_Plus, script de conversion `cvt_onnx_to_trt.py`.
- Configuration en ligne/streaming et hors ligne décrites dans le dépôt ; relire le README à jour pour les arguments exacts de la version installée plutôt que de recopier d'anciens exemples.

## Pièges et défauts réels
- TensorRT lié à l'architecture GPU : un moteur compilé ne se déplace pas tel quel entre générations de cartes.
- Environnement de test ancien (CentOS 7.2) : écarts possibles sur distributions récentes, figer les versions.
- Temps réel annoncé sur A100 : ne pas promettre la même latence sur carte grand public sans mesure.
- Comme JoyVASA, vérifier la synchro en français sur extrait avant production.

## Limites honnêtes
- Pas d'émotion nommée documentée ; contrôle du mouvement, pas un sélecteur de sentiments.
- Installation plus technique qu'un modèle Gradio clé en main.

## Critères qualité (vérifier avant livraison)
- Synchro bouche : fermer les yeux et écouter, puis regarder en muet ; les fermetures bilabiales (p, b, m) doivent coïncider.
- Identité : comparer première frame générée et portrait source (forme du visage, dents, lunettes, cheveux).
- Tête et regard : pas de glissement du crâne, clignements présents, regard stable sans dérive.
- Netteté : zoom 200 % sur bouche et yeux ; rejeter dents fondues, contours doubles, peau plastique.
- Temporalité : aucun saut de pose entre segments, pas de scintillement du fond ni des épaules.
- Audio : voix originale intacte, aucun écrêtage, durée vidéo = durée audio à une frame près.
- Format utilisateur : exporter en 720p par défaut, sans filigrane, clips courts image-to-video assemblés ensuite.
- Divulgation : signaler que la vidéo est générée par IA quand elle est publiée.

## Comparaison honnête vs Wav2Lip
- Wav2Lip ne régénère que la zone de la bouche sur une vidéo existante : tête, regard et émotions restent ceux de la vidéo d'origine, et la bouche régénérée est la zone la plus floue de l'image.
- Ici, le mouvement facial complet (bouche, expression, pose de tête selon le modèle) est synthétisé, ce qui donne une performance cohérente à partir d'une seule photo.
- En échange, Wav2Lip reste plus simple et plus léger quand on a déjà une vraie vidéo de la personne et qu'on veut seulement corriger les lèvres (doublage).
- Aucun de ces modèles ne garantit une synchro labiale parfaite en français : tester sur 5 secondes avant tout long rendu.

## Routage rapide dans la famille portrait parlant
- Photo + audio, commercial, GPU moyen : tester Ditto puis EchoMimicV3 Flash.
- Photo + audio, expression générée, animaux ou stylisé : JoyVASA.
- Vidéo de conduite disponible : LivePortrait, contrôle régional.
- Émotion nommée en recherche : FLOAT ; contrôle séparé bouche/pose/émotion : EDTalk.
- Style de parole par référence, académique : DreamTalk.
- Pose contrôlable et mouvement vif : AniTalker ; diffusion photoréaliste 512 : AniPortrait.
- Réglages pose/visage/lèvres séparés : Hallo, en gardant l'avertissement langue anglaise.
- Baseline simple ou repli : SadTalker, en sachant ses limites 2023.
- VASA-1 : aucun local, Azure Photo Avatar avec consentement vérifié, ou modèle ouvert.
- Toujours comparer sur le même extrait de 5 s, même photo, même voix, avant de choisir.
- Noter pour chaque test : modèle, paramètres, graine, temps mesuré, VRAM mesurée, défauts vus.
