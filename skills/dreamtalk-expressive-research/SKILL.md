---
name: dreamtalk-expressive-research
description: >-
  Use when studying expressive talking-head generation with speaking-style and head-pose references from 3DMM sequences, in academic research only. Not for production: public checkpoint downloads were discontinued and must be requested by email for academic use. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# DreamTalk — styles de parole par diffusion (recherche)

## Ce que c'est
DreamTalk (Alibaba Tongyi / ali-vilab) : diffusion pour têtes parlantes expressives, expert lèvres sensible au style et prédicteur de style depuis l'audio, références de style et de pose en séquences 3DMM. Dépôt officiel : ali-vilab/dreamtalk sur GitHub.

## Supériorité concrète vs Wav2Lip
- Style de parole transférable : la manière de parler (neutre, surpris, niveaux d'intensité dans les exemples officiels) vient d'une référence, pas seulement les phonèmes.
- Pose de tête séparée du style, via fichier de pose 3DMM.
- Expression prédite depuis l'audio sans référence d'expression ni texte, selon le README.
- Résolution de sortie : non indiquée dans les extraits officiels lus.

## Prérequis réels
- Python 3.7.0 (environnement du README), PyTorch, FFmpeg, dlib selon l'installation officielle : pile ancienne, à isoler.
- Checkpoints : téléchargement public arrêté pour impact social ; demande par e-mail à mayf18@mails.tsinghua.edu.cn, consentement à un usage académique uniquement.
- Licence : fichier MIT dans le dépôt MAIS README explicite « RESEARCH/NON-COMMERCIAL USE ONLY » ; appliquer la restriction la plus stricte.
- GPU/VRAM : non indiqués dans la doc officielle ; `--device=cpu` ajouté par contribution fusionnée, vitesse CPU non documentée.

## Étapes
1. Vérifier l'usage académique et le consentement documenté ; sinon choisir un autre modèle.
2. Obtenir les checkpoints par la voie officielle, les placer dans `checkpoints`.
3. Préparer audio, image source, fichier style 3DMM `.mat`, fichier pose `.mat` (exemples fournis dans `data/`).
4. Lancer : `python inference_for_demo_video.py --wav_path audio.m4a --style_clip_path style.mat --pose_path pose.mat --image_path portrait.png --cfg_scale 1.0 --max_gen_len 30 --output_name sortie`
5. Pour ses propres références, extraire les 3DMM depuis une vidéo selon les scripts de prétraitement cités (PIRenderer/FOMM), vidéo 25 fps recadrée.
6. Exporter 720p sans filigrane pour l'étude.

## Paramètres réels (README officiel)
- `--wav_path`, `--style_clip_path`, `--pose_path`, `--image_path`, `--cfg_scale` (exemple 1.0), `--max_gen_len` (exemple 30), `--output_name`, `--device`.
- Exemples officiels : style neutre niveau 1, surpris niveau 3.

## Pièges et défauts réels
- Sans checkpoints obtenus légalement, le modèle est inutilisable : ne jamais prendre un miroir tiers.
- Pile Python 3.7 : conflits de dépendances probables sur machine moderne, conteneur ou env isolé obligatoire.
- Références 3DMM à produire soi-même pour un style personnalisé : étape lourde, souvent le vrai coût.
- Ne pas présenter comme remplaçant commercial de Hedra/AKOOL : la licence l'interdit.

## Limites honnêtes
- Valeur = référence de recherche sur le style expressif ; pour livrer, préférer FLOAT (émotion, aussi non commercial) ou les modèles Apache-2.0.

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
