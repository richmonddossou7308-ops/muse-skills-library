---
name: joyvasa-audio-expression
description: >-
  Use when turning one portrait photo plus a speech audio into a talking video with generated head motion and facial dynamics, including animal or stylized faces. Not for exact emotion labels or real-time streaming: expression control refinement and real-time are stated future work. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# JoyVASA — photo + audio, expression par diffusion

## Ce que c'est
JoyVASA (JD Health / Zhejiang University) génère la dynamique faciale et le mouvement de tête depuis l'audio par un transformeur de diffusion, indépendant de l'identité, puis rend avec le moteur LivePortrait. Code officiel : https://github.com/jdh-algo/JoyVASA
Entraîné sur un mélange de données chinoises privées et anglaises publiques, présenté comme multilingue ; le français n'est pas garanti.

## Supériorité concrète vs Wav2Lip
- Une seule photo suffit : tête, expression et bouche sont générées ensemble, là où Wav2Lip exige une vidéo existante et ne touche que la bouche.
- Mouvement découplé de l'identité : même séquence de mouvement applicable à un portrait humain, un tableau ou un animal.
- Vidéos longues par fenêtre glissante de diffusion, selon le README.
- Résolution de sortie : non indiquée dans la doc officielle lue ; vérifier sur un test avant de promettre du 720p natif (upscale propre ensuite si besoin).

## Prérequis réels
- Python 3.10, FFmpeg, checkpoints JoyVASA (HuggingFace `jdh-algo/JoyVASA`, git-lfs) + poids LivePortrait + encodeur audio wav2vec2/HuBERT + détecteur InsightFace : installation multi-modèles, prévoir le temps.
- GPU : VRAM minimale non indiquée dans la doc officielle. Des guides tiers citent des cartes grand public, mais ce n'est pas un chiffre officiel : tester.
- CPU : non documenté comme voie d'inférence ; ne pas promettre.
- Licence : MIT pour le code JoyVASA ; les dépendances gardent leurs licences, notamment InsightFace non commercial (voir LivePortrait) : vérifier avant usage commercial.

## Étapes
1. Consentement documenté photo + voix.
2. Portrait net, visage détectable, pose proche de frontale ; audio propre, une seule voix, sans musique forte.
3. Installer l'environnement et placer chaque checkpoint à l'endroit attendu par le README (ne pas improviser les chemins).
4. Humain : `python inference.py -r portrait.png -a voix.wav --animation_mode human --cfg_scale 2.0`
5. Animal : même commande avec `--animation_mode animal`. Ne jamais mélanger mode et type d'image (avertissement du README).
6. Tester `--cfg_scale` autour de 2.0 : le README indique qu'il change expressions et poses ; monter progressivement, comparer sur 5 s.
7. Exporter en 720p sans filigrane, assembler les clips courts.

## Paramètres réels (README officiel)
- `-r` image de référence, `-a` audio, `--animation_mode human|animal`, `--cfg_scale` (exemple officiel 2.0).
- Interface web Gradio fournie dans le dépôt.
- Aucun paramètre d'émotion nommée (joie, tristesse) dans le README : l'expression vient de l'audio et du cfg_scale.

## Pièges et défauts réels
- Lip-sync meilleur en chinois et anglais (données d'entraînement) : en français, contrôler chaque fermeture de bouche sur un extrait test.
- Temps réel et contrôle fin d'expression annoncés comme travaux futurs : ne pas vendre du live ni une émotion précise.
- Portrait flou, de profil ou visage petit : le rendu LivePortrait hérite des défauts de déformation.
- Installation fragile : plusieurs dépôts de poids, versions épinglées ; figer l'environnement une fois fonctionnel.

## Limites honnêtes
- Pas de contrôle d'émotion par étiquette ; pour cela voir FLOAT ou EDTalk.
- Qualité bouche inférieure aux modèles de lip-sync spécialisés sur vidéo existante.
- Licence commerciale à valider à cause du détecteur InsightFace.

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
