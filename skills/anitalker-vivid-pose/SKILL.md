---
name: anitalker-vivid-pose
description: >-
  Use when animating a single portrait from audio with vivid diverse facial motion and optional head pose, location and scale control. Not for non-English-first work without a sync test: training is primarily English speech. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# AniTalker — mouvement vif, pose contrôlable

## Ce que c'est
AniTalker (X-LANCE, ACM MM 2024) : encodage de mouvement facial découplé de l'identité, diffusion audio-vers-mouvement avec adaptateur de variance. Dépôt officiel : https://github.com/X-LANCE/AniTalker
Deux étapes : encodeur de mouvement + renderer, puis génération depuis l'audio (MFCC public, HuBERT selon version du README).

## Supériorité concrète vs Wav2Lip
- Mouvement facial complet et varié (expressions, micro-mouvements, tête) depuis une photo, contre bouche seule sur vidéo existante.
- Contrôle de pose yaw/pitch/roll, et selon checkpoint position/échelle du visage.
- Diversité : plusieurs rendus plausibles pour le même audio via la diffusion et la graine.
- Résolution : super-résolution visage optionnelle mentionnée dans les guides du dépôt ; résolution native non indiquée clairement dans le README lu, vérifier sur test.

## Prérequis réels
- Python 3.9.0, PyTorch 1.8.0, CUDA 11.1 (README) : pile ancienne, environnement isolé.
- Checkpoints dans `ckpts` : stage1 + stage2 selon contrôle voulu (audio seul, pose, contrôle complet).
- GPU/VRAM : non indiqués dans la doc officielle. CPU : non documenté.
- Licence : Apache-2.0 pour le code ; le disclaimer précise démonstration académique, pas un produit formel, responsabilité de l'utilisateur.
- Poids HuBERT : le README historique dit ne pas prévoir leur publication vu le réalisme ; vérifier l'état actuel du dépôt, sinon MFCC, moins expressif selon les auteurs.

## Étapes
1. Consentement documenté ; portrait tête centrée, regard de face de préférence.
2. Choisir le checkpoint stage2 selon le contrôle : audio seul, pose seule, ou complet.
3. Face frontale : garder pose_yaw/pitch/roll à 0. Exemple officiel : `python ./code/demo_audio_generation.py --infer_type mfcc_pose_only --stage1_checkpoint_path ckpts/stage1.ckpt --stage2_checkpoint_path ckpts/stage2_pose_only.ckpt --test_image_path portrait.jpg --test_audio_path voix.wav --result_path results/test/ --control_flag True --seed 0 --pose_yaw 0 --pose_pitch 0 --pose_roll 0`
4. Tourner la tête par petits pas (exemple officiel yaw 0.25) en restant proche de l'angle du portrait.
5. Tester plusieurs graines sur 5 s, garder la plus naturelle, puis rendre le clip court complet en 720p sans filigrane.

## Paramètres réels (README officiel)
- `--infer_type`, `--stage1_checkpoint_path`, `--stage2_checkpoint_path`, `--test_image_path`, `--test_audio_path`, `--result_path`, `--control_flag`, `--seed`, `--pose_yaw`, `--pose_pitch`, `--pose_roll`.
- Bonnes pratiques officielles : pose proche du portrait, tête centrée, parole anglaise, regard frontal.

## Pièges et défauts réels
- Angle généré loin de l'angle source : déformation 2D annoncée par les auteurs.
- Français : entraînement surtout anglais, synchro à valider phonème par phonème sur extrait.
- Accessoires, coiffure, fond : séparation imparfaite signalée dans les limites du modèle.
- Biais démographiques des données signalés par les auteurs : tester sur le visage réel du projet, pas sur la démo.

## Limites honnêtes
- Pas d'émotion nommée ; l'expressivité vient de l'audio et de la graine.
- Pile logicielle datée : coût d'installation réel à annoncer avant de promettre un délai.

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
