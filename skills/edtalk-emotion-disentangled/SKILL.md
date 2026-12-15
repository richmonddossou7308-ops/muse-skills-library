---
name: edtalk-emotion-disentangled
description: >-
  Use when controlling mouth shape, head pose and emotional expression independently from audio or video, with eight preset sentiments or an expression reference. Not for turnkey production: research code, Python 3.8 era, checkpoints via external links. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# EDTalk — bouche, pose, émotion séparées

## Ce que c'est
EDTalk (Shanghai Jiao Tong University / NetEase Fuxi, ECCV 2024) décompose la dynamique faciale en trois espaces latents légers et orthogonaux : bouche, pose, expression. Dépôt officiel : https://github.com/tanshuai0219/EDTalk
Deux réglages : EDTalk-A piloté par audio, EDTalk-V piloté par vidéo.

## Supériorité concrète vs Wav2Lip
- Contrôle séparé : changer l'émotion sans toucher à la synchro bouche, ou figer la pose en gardant l'expression.
- Huit sentiments prédéfinis extraits dans la base d'expression, utilisables directement selon le README.
- Référence d'expression possible par image ou vidéo, en plus de l'audio.
- Résolution de sortie : non indiquée dans la doc officielle lue.

## Prérequis réels
- Python 3.8 et PyTorch (versions du README) ; checkpoints à télécharger et placer dans `./ckpts`.
- GPU/VRAM : non indiqués dans la doc officielle. CPU : non documenté.
- Licence : Apache-2.0 selon les métadonnées du dépôt ; relire le fichier LICENSE du dépôt avant tout usage commercial, et vérifier les composants tiers.

## Étapes
1. Consentement documenté photo, voix et éventuelle référence d'expression.
2. Préparer une image source recadrée proprement ; le README avertit que le recadrage demande des essais (`increase_ratio` dans l'outil de crop).
3. Sentiment prédéfini : `python demo_EDTalk_A_using_predefined_exp_weights.py --source_path image --audio_driving_path audio --pose_driving_path pose --exp_type TYPE --save_path sortie`
4. Ou référence d'expression : `python demo_EDTalk_A.py` avec les mêmes entrées plus la référence.
5. Comparer au moins deux sentiments sur le même extrait de 5 s avant de choisir.
6. Exporter 720p sans filigrane.

## Paramètres réels (README officiel)
- `--source_path`, `--audio_driving_path`, `--pose_driving_path`, `--exp_type`, `--save_path`.
- Interface `webui_emotions.py` mentionnée dans le README.
- Pour une comparaison neutre sans émotion, le README recommande le script lip+pose dédié.

## Pièges et défauts réels
- Recadrage source mal réglé : visage déformé ou expression écrasée, c'est le piège principal signalé.
- Code de recherche 2024, entraînement seulement partiellement publié : installation à figer, pas de support produit.
- Émotion forte + pose ample : les espaces sont découplés mais le rendu reste un warping 2D, artefacts possibles aux contours.
- Vérifier la synchro bouche après chaque changement d'expression, même si le découplage promet l'indépendance.

## Limites honnêtes
- Moins clé en main que Ditto/EchoMimicV3 ; valeur principale = contrôle fin bouche/pose/émotion pour tests et comparatifs.
- Français non documenté : tester la synchro sur voix française.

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
