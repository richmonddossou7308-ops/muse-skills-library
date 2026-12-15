---
name: aniportrait-audio-diffusion
description: >-
  Use when generating a photorealistic 512x512 talking portrait from a reference image plus audio, or reenacting from a reference video, with pose templates. Not for lightweight machines: SD1.5 diffusion stack, GPU required, VRAM not stated in official README. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# AniPortrait — diffusion photoréaliste audio/vidéo

## Ce que c'est
AniPortrait (Tencent Games Zhiji) : audio vers mesh facial 3D et pose de tête, projetés en landmarks, puis diffusion Stable Diffusion 1.5 avec ReferenceNet et module de mouvement. Dépôt officiel : https://github.com/Zejun-Yang/AniPortrait
Trois voies : audio-driven, face reenactment vidéo, self-driven par pose.

## Supériorité concrète vs Wav2Lip
- Rendu photoréaliste complet du visage et de la tête depuis une photo, expression et pose générées, contre bouche seule floue.
- Contrôle de pose par gabarit ou vidéo de référence, en plus de l'audio.
- Sortie documentée 512x512 (`-W 512 -H 512`), longueur réglable en frames (`-L`, exemple 300).
- En échange : diffusion lente et lourde, identité parfois dérivante sur les longs clips.

## Prérequis réels
- Python >= 3.10, CUDA 11.7 recommandé par le README ; poids dans `pretrained_weights` (denoising/reference UNet, pose guider, motion module, audio2mesh, film net) + base SD1.5, VAE, encodeur image, wav2vec2.
- GPU/VRAM : non indiqués dans le README officiel ; ne pas promettre de chiffre, tester sur la carte cible. CPU : non documenté.
- Licence : Apache-2.0 pour le code ; vérifier les licences des poids de base SD1.5 et composants avant usage commercial.

## Étapes
1. Consentement documenté ; image de référence nette, visage bien visible.
2. Placer tous les poids aux chemins des configs ; renseigner audio et image dans `configs/prompts/animation_audio.yaml`.
3. Audio : `python -m scripts.audio2vid --config ./configs/prompts/animation_audio.yaml -W 512 -H 512`
4. Pose personnalisée : `python -m scripts.generate_ref_pose --ref_video pose.mp4 --save_path pose.npy` puis référencer dans la config.
5. Reenactment : `python -m scripts.vid2vid --config ./configs/prompts/animation_facereenac.yaml -W 512 -H 512`
6. Clips courts, contrôle identité frame par frame, export 720p sans filigrane.

## Paramètres réels (README officiel)
- `--config`, `-W`, `-H`, `-L` nombre de frames ; démo Gradio officielle : taille 512, steps 25, cfg 3.5, seed 42, fps 30.
- Configs séparées audio, reenactment, self-driven dans `configs/prompts/`.

## Pièges et défauts réels
- Dérive d'identité et dents instables sur longues durées : générer court, assembler.
- Pose gabarit inadaptée au portrait : tête qui flotte, cou étiré.
- Installation multi-poids SD1.5 : chemins de config à vérifier un par un, échec tardif fréquent.
- Audio2pose : le README historique annonçait une publication ultérieure après optimisation ; vérifier l'état des poids avant de promettre la pose depuis l'audio seul.

## Limites honnêtes
- Pas d'émotion nommée ; expressivité via audio et pose.
- Plus lent et plus lourd que JoyVASA/Ditto pour un simple portrait parlant.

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
