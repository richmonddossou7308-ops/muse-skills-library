---
name: float-emotion-portrait
description: >-
  Use when generating a talking portrait from one frontal photo plus audio with speech-driven emotion enhancement or a redirected named emotion, for research or non-commercial tests. Not for commercial work: CC BY-NC-ND 4.0, research only. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# FLOAT — émotion pilotée ou redirigée (recherche)

## Ce que c'est
FLOAT (DeepBrain AI Research, ICCV 2025) : flow matching dans un espace latent de mouvement orthogonal appris, conditionnement frame par frame, renforcement émotionnel piloté par la parole. Dépôt officiel : deepbrainai-research/float sur GitHub, page projet https://deepbrainai-research.github.io/float/
Code d'inférence et checkpoints publiés ; code d'entraînement non publié, dépôt présenté comme démonstration de recherche en un seul dépôt.

## Supériorité concrète vs Wav2Lip
- Émotion : amplification de l'émotion contenue dans la voix, ou redirection vers une émotion nommée, ce que Wav2Lip ne sait pas faire.
- Mouvement temporellement cohérent généré dans un latent de mouvement, avec moins d'étapes d'échantillonnage que la diffusion pixel selon les auteurs.
- Tête et expression entières synthétisées depuis une photo, pas seulement la bouche.
- Résolution de sortie : non indiquée dans le README officiel lu.

## Prérequis réels
- Python 3.8.5, torch 2.0.1 CUDA 11.8 ; testé par les auteurs sur Linux, GPU A100 et V100.
- VRAM minimale : non indiquée dans la doc officielle.
- CPU : non documenté ; considérer GPU obligatoire.
- Checkpoints : `float.pth` + wav2vec2-base-960h + reconnaisseur d'émotion wav2vec anglais.
- Licence : Creative Commons Attribution-NonCommercial-NoDerivatives 4.0, recherche uniquement ; contact commercial indiqué dans le README. Aucun usage client payant sans accord écrit.

## Étapes
1. Consentement documenté ; vérifier que l'usage est bien non commercial/recherche.
2. Photo frontale : le modèle est entraîné sur des poses frontales, le non-frontal dégrade le résultat (avertissement officiel).
3. Audio propre ; si musique de fond forte, extraire la voix avant (le README suggère ClearVoice).
4. Émotion depuis l'audio : `python generate.py --ref_path portrait.png --aud_path voix.wav --seed 15 --a_cfg_scale 2 --e_cfg_scale 1 --ckpt_path ./checkpoints/float.pth`
5. Émotion redirigée : ajouter `--emo happy` (sept émotions : angry, disgust, fear, happy, neutral, sad, surprise).
6. Intensité : `--e_cfg_scale` défaut 1 ; le README suggère 5 à 10 pour une émotion plus marquée, tester par paliers.
7. `--no_crop` seulement si le recadrage auto nuit ; il peut dégrader la performance selon le README.

## Paramètres réels (README officiel)
- `--ref_path`, `--aud_path`, `--seed`, `--a_cfg_scale` (exemple 2), `--e_cfg_scale` (défaut 1), `--emo`, `--ckpt_path`, `--no_crop`.
- Recadrage visage automatique avec padding noir possible : inspecter le cadrage avant rendu long.

## Pièges et défauts réels
- Licence ND : pas de dérivés distribués non plus ; ne pas l'intégrer à un produit.
- Émotion redirigée forte (e_cfg_scale élevé) : grimace caricaturale, bouche qui ne suit plus les phonèmes.
- Photo non frontale, lunettes épaisses, barbe dense : résultats sous-optimaux annoncés.
- Dépôt sans maintenance promise : figer les versions, ne pas attendre de correctifs.

## Limites honnêtes
- Recherche uniquement : pour un livrable commercial, choisir Ditto, EchoMimicV3 ou AniPortrait (Apache-2.0).
- Pas de corps ni de gestuelle ; portrait frontal seulement.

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
