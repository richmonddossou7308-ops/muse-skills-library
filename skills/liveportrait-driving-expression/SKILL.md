---
name: liveportrait-driving-expression
description: >-
  Use when animating one portrait photo or video with the expressions, blinking, gaze and head pose of a short driving video, with regional control (expression, pose, lips, eyes). Not for audio-only input: LivePortrait needs a driving video or image, pair it with JoyVASA or Ditto for photo plus audio. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# LivePortrait — expression pilotée par vidéo

## Ce que c'est
LivePortrait (Kuaishou / Kling) transfère le mouvement d'une vidéo de conduite vers un portrait source : expressions, clignements, regard, pose de tête, avec modules de stitching (raccord au cadre source) et de retargeting (contrôle yeux/lèvres). Code officiel : https://github.com/KlingTeam/LivePortrait
C'est le moteur de rendu derrière JoyVASA et Ditto ; seul, il ne comprend pas l'audio.

## Supériorité concrète vs Wav2Lip
- Netteté : déformation de l'apparence source plutôt que régénération d'une bouche basse résolution ; identité et texture mieux préservées.
- Tête et émotions : pose, regard, clignements et expression complète copiés de la vidéo de conduite, pas seulement les lèvres.
- Contrôle régional documenté : `--animation_region` vaut `exp`, `pose`, `lip`, `eyes` ou `all`.
- Résolution : le README recommande une vidéo de conduite carrée 1:1 (ex. 512x512 ou 256x256) ; résolution de sortie maximale non indiquée dans la doc officielle lue.

## Prérequis réels
- Python 3.10 (conda), git, FFmpeg ; poids via HuggingFace `KlingTeam/LivePortrait` dans `pretrained_weights`.
- GPU NVIDIA recommandé ; macOS Apple Silicon supporté en mode humains (README : environ 20x plus lent qu'une RTX 4090, `PYTORCH_ENABLE_MPS_FALLBACK=1`).
- VRAM minimale : non indiquée dans la doc officielle. Ne pas promettre un chiffre.
- CPU pur : non documenté dans le README ; ne pas le présenter comme faisable sans test.
- Licence : code MIT, MAIS les modèles de détection InsightFace fournis sont réservés à la recherche non commerciale ; pour un usage commercial, le fichier LICENSE demande de les retirer et remplacer. X-Pose (mode animaux) : recherche scientifique non commerciale.
- CUDA Windows 12.4/12.6 : problèmes connus signalés, le README suggère 11.8 pour la stabilité.

## Étapes
1. Vérifier consentement documenté de la personne du portrait ET de la personne de la vidéo de conduite.
2. Préparer le portrait source net, visage dégagé, expression neutre de préférence.
3. Préparer la conduite : carrée 1:1, centrée tête, épaules quasi immobiles, première frame frontale neutre ; sinon `--flag_crop_driving_video`.
4. Lancer : `python inference.py -s source.jpg -d driving.mp4` (source vidéo aussi acceptée pour l'édition v2v).
5. Régler la région : `--animation_region exp|pose|lip|eyes|all` ; image de conduite acceptée pour un transfert d'expression fixe.
6. Utiliser les gabarits de mouvement `.pkl` générés pour réutiliser une conduite sans conserver la vidéo (vie privée).
7. Exporter le résultat propre (pas la version concaténée de contrôle) en 720p, sans filigrane.

## Paramètres réels (README officiel)
- `-s` source image ou vidéo, `-d` conduite vidéo, image ou `.pkl`.
- `--flag_crop_driving_video`, `--scale_crop_driving_video`, `--vy_ratio_crop_driving_video` pour le recadrage auto.
- `--animation_region` et mode image-conduite (changelog 2024-08-19) ; `--flag_relative_motion` pour limiter la fuite d'identité.
- `--flag_do_torch_compile` (Gradio, Linux) : première inférence d'optimisation environ une minute, ensuite 20-30 % plus rapide selon le README ; non supporté Windows/macOS.
- Mode animaux : `inference_animals.py`, Linux/Windows NVIDIA uniquement, op CUDA `MultiScaleDeformableAttention` à compiler.

## Pièges et défauts réels
- Première frame de conduite non neutre ou non frontale : expression de base faussée sur tout le clip.
- Épaules qui bougent beaucoup : déformations du cou et du fond, le modèle est centré tête.
- Conduite très expressive sur portrait de profil : étirement des joues, dents inventées.
- Le résultat suit la conduite, pas l'audio : si la conduite parle une autre langue, les lèvres ne suivront pas la voix française.
- Ne pas confondre la vidéo `_concat.mp4` de contrôle avec le livrable.

## Limites honnêtes
- Pas d'audio en entrée : pour photo + voix, passer par JoyVASA ou Ditto qui génèrent le mouvement puis rendent avec ce type de moteur.
- Pas de corps, pas de mains, pas de changement de décor.
- Licence commerciale conditionnée au remplacement du détecteur InsightFace.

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

## Mode CPU officiel et machine réelle (4 cœurs partagés, 7,8 Go RAM, ~2,1 Go dispo, aucun GPU)
- Le README officiel ne documente aucune voie CPU : Linux/Windows supposent CUDA, macOS suppose Apple Silicon MPS (environ 20x plus lent qu'une RTX 4090 selon le README), Intel explicitement non testé/non supporté, et `requirements.txt` épingle onnxruntime-gpu.
- Il existe bien un flag dans le code officiel : `flag_force_cpu` dans la config d'inférence force `device = 'cpu'` (visible dans l'historique du dépôt KlingAIResearch/LivePortrait) ; vérifier le nom CLI exact avec `python inference.py -h` sur la copie installée avant de l'utiliser.
- RAM requise officielle : non indiquée. Vitesse CPU officielle : non chiffrée.
- Vitesse CPU sourcée tierce : un projet tiers mesurant LivePortrait forcé CPU rapporte environ 20 s à 1 minute par frame sur CPU portable ; calcul simple, 5 s à 25 fps = 125 frames, soit environ 42 minutes à 2 heures. Estimation, pas une mesure sur cette machine.
- Poids humains de base selon le tableau officiel speed.md : 3,3 + 108 + 212 + 174 + 2,3 = environ 500 Mo, hors landmark.onnx et modèles InsightFace.
- Licence exacte : code MIT, mais modèles de détection InsightFace fournis réservés à la recherche non commerciale ; usage commercial = les retirer et remplacer, selon le fichier LICENSE.
- Verdict machine réelle : non viable en production sur 4 cœurs partagés et 2,1 Go RAM dispo, et de toute façon pas piloté par audio. Qualité d'expression supérieure à Wav2Lip, mais Wav2Lip CPU reste praticable là où LivePortrait CPU ne l'est pas.
- Pour photo + audio sur cette machine, router vers DH_live_mini ; LivePortrait seulement avec GPU loué ou conduite vidéo et temps accepté.
