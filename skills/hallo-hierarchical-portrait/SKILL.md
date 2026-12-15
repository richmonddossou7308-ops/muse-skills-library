---
name: hallo-hierarchical-portrait
description: >-
  Use when generating a talking portrait from a square frontal photo plus English WAV audio, tuning pose, face and lip weights separately. Not for French-first audio without a test: training data is English only per the official README. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# Hallo — diffusion hiérarchique, poids pose/visage/lèvres

## Ce que c'est
Hallo (Fudan Generative Vision) : synthèse visuelle hiérarchique pilotée par audio pour animation de portrait, décomposition pose, visage et lèvres. Dépôt officiel : https://github.com/fudan-generative-vision/hallo
Hallo2 ajoute longue durée et super-résolution vidéo ; ce skill couvre la base Hallo et ses réglages.

## Supériorité concrète vs Wav2Lip
- Photo + audio vers tête complète expressive, contre bouche seule sur vidéo existante.
- Réglages séparés `--pose_weight`, `--face_weight`, `--lip_weight` : renforcer les lèvres sans figer la tête, ou l'inverse.
- Diffusion avec conditionnement hiérarchique : identité et expression mieux tenues que les warpings anciens.
- Résolution native : non indiquée dans les extraits officiels lus ; Hallo2 documente une super-résolution séparée.

## Prérequis réels
- Image carrée, visage 50-70 % du cadre, frontal, rotation inférieure à 30 degrés, pas de profil (exigences officielles).
- Audio WAV, anglais uniquement selon le README, voix claire, musique de fond tolérée.
- Modèles pré-entraînés à télécharger dans `pretrained_models`.
- GPU/VRAM : non indiqués dans le README officiel lu ; diffusion SD, prévoir une carte confortable et mesurer. CPU : non documenté.
- Licence : MIT pour le dépôt ; vérifier poids et composants tiers avant commercial.

## Étapes
1. Consentement documenté ; recadrer le portrait en carré, visage dominant et frontal.
2. Préparer un WAV propre ; pour du français, tester d'abord 5 s et juger la synchro sans complaisance.
3. Lancer : `python scripts/inference.py --source_image portrait.jpg --driving_audio voix.wav`
4. Régler par petits pas `--lip_weight` si la bouche est molle, `--pose_weight` si la tête bouge trop ou pas assez, `--face_weight` pour l'expression, `--face_expand_ratio` pour la zone visage.
5. Longue durée : voie Hallo2 `scripts/inference_long.py --config ./configs/inference/long.yaml`, puis super-résolution `scripts/video_sr.py` si besoin.
6. Exporter 720p sans filigrane.

## Paramètres réels (README officiel)
- `--source_image`, `--driving_audio`, `--output`, `--config`, `--pose_weight`, `--face_weight`, `--lip_weight`, `--face_expand_ratio`.
- Sortie par défaut dans `.cache/output.mp4` selon la doc.

## Pièges et défauts réels
- Anglais d'entraînement : en français, fermetures de bouche et voyelles peuvent glisser ; ne pas livrer sans contrôle.
- Portrait non carré ou visage trop petit : chute de qualité annoncée par les exigences d'entrée.
- Poids lip trop fort : bouche sur-articulée, dents déformées ; monter par paliers.
- Diffusion lente : annoncer le temps de rendu mesuré, pas une estimation inventée.

## Limites honnêtes
- Pas d'émotion nommée ; réglage par poids, pas par sentiment.
- Pour du français commercial, comparer avec Ditto/EchoMimicV3 sur le même extrait avant de choisir.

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
