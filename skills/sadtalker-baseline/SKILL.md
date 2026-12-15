---
name: sadtalker-baseline
description: >-
  Use when a simple, well-known photo plus audio talking head is enough as a baseline or fallback, with 256 or 512 beta face model and optional GFPGAN enhancement. Not for premium expressive work: 2023 generation, head motion and expression trail Ditto, JoyVASA and EchoMimicV3. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# SadTalker — baseline ancienne génération

## Ce que c'est
SadTalker (CVPR 2023) : une image portrait + audio = vidéo de tête parlante, coefficients de mouvement 3D appris, modes still, référence, resize et pleine image. Dépôt officiel : https://github.com/OpenTalker/SadTalker
À positionner honnêtement : référence historique et solution de repli, pas le meilleur choix qualité en 2026.

## Supériorité concrète vs Wav2Lip
- Crée la vidéo depuis une photo : pose de tête et expression synthétisées, Wav2Lip exige une vidéo et ne fait que la bouche.
- Modèle visage 512x512 bêta en plus du 256, enhancer GFPGAN optionnel pour la netteté.
- Modes still (corps quasi fixe, naturel) et pleine image pour garder le cadrage d'origine.
- En échange, synchro et naturel du mouvement inférieurs aux modèles de diffusion récents ; bouche parfois molle sur les consonnes.

## Prérequis réels
- Python 3.8, torch 1.12.1 CUDA 11.3 dans le README Linux, FFmpeg ; checkpoints via script de téléchargement ou releases.
- GPU/VRAM : non indiqués dans le README officiel. CPU : non documenté comme voie pratique.
- Licence : Apache-2.0, restriction non commerciale retirée selon le README ; composants tiers (GFPGAN, facexlib) sous leurs licences.
- Filigrane : ajouté en v0.0.2 puis retiré dans une version ultérieure selon le changelog ; utiliser une version récente et vérifier l'absence de logo sur la sortie.

## Étapes
1. Consentement documenté photo + voix.
2. Installer l'environnement isolé et télécharger les modèles (`bash scripts/download_models.sh`).
3. Base : `python inference.py --driven_audio voix.wav --source_image portrait.png --enhancer gfpgan`
4. Pleine image naturelle : ajouter `--still --preprocess full --enhancer gfpgan`.
5. Comparer 256 et 512 sur le même extrait ; le 512 est étiqueté bêta.
6. Exporter 720p sans filigrane ; si GFPGAN plastifie la peau, comparer sans enhancer.

## Paramètres réels (README officiel)
- `--driven_audio`, `--source_image` (image ou vidéo), `--result_dir`, `--still`, `--preprocess full`, `--enhancer gfpgan`.
- WebUI Gradio locale `app_sadtalker.py`, extension stable-diffusion-webui.
- Résultats dans `results/<horodatage>/`.

## Pièges et défauts réels
- Mouvement de tête parfois mécanique, expression limitée : ne pas le vendre comme équivalent Hedra premium.
- GFPGAN peut changer l'identité (dents, yeux) : toujours comparer avec et sans.
- Pile 2023 : dépendances anciennes, beaucoup d'issues ouvertes, prévoir du dépannage.
- Audio bruité ou musique : pose et bouche se dégradent, nettoyer la voix avant.

## Limites honnêtes
- Baseline de comparaison et repli rapide ; pour un livrable expressif, tester Ditto ou EchoMimicV3 d'abord.
- Pas de contrôle d'émotion nommée.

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
- Flag officiel dans `inference.py` du dépôt OpenTalker/SadTalker : `--cpu` force le CPU ; sans CUDA, le code bascule aussi en CPU (`args.device = "cpu"`).
- Commande CPU minimale : `python inference.py --source_image portrait.png --driven_audio voix.wav --size 256 --preprocess crop --cpu` — sans `--enhancer gfpgan`, sans 512.
- Attention à ne pas confondre : `--use-cpu all --no-half` cité dans `webui.sh` concerne l'extension stable-diffusion-webui, pas le CLI SadTalker.
- RAM requise officielle : non indiquée dans le README ; seule mention mémoire du dépôt relevée : `webui.sh` demande au moins 10 Go de RAM dans le cas AMD Renoir sans le mode CPU.
- Vitesse CPU sourcée (mesure tierce sadtalker.ai, pas officielle) : clip de 11,3 s en 256 px, 1 h 24 sur Colab CPU 2 vCPU AMD EPYC, pic RAM 3,4 Go, soit environ 451x la durée audio.
- Verdict machine réelle : pic mesuré 3,4 Go supérieur aux ~2,1 Go disponibles, donc risque swap/OOM et lenteur extrême ; un clip de 5 s prendrait vraisemblablement des dizaines de minutes. À ne lancer qu'en test court, autres charges fermées, jamais en promesse de délai.
- Poids à télécharger pour la voie CPU 256/crop : `SadTalker_V0.0.2_256.safetensors` environ 725 Mo + `mapping_00229-model.pth.tar` environ 156 Mo (tailles relevées sur les miroirs HuggingFace des checkpoints) ; éviter le 512 et GFPGAN sur CPU.
- Licence exacte : Apache-2.0 selon le README officiel, restriction non commerciale retirée ; composants tiers GFPGAN/facexlib sous leurs licences.
- Qualité vs Wav2Lip sur CPU : SadTalker crée tête, expression et pose depuis une photo, supérieur en performance complète ; mais sur cette machine Wav2Lip reste l'outil CPU praticable pour corriger une bouche sur vidéo existante, car il ne régénère que la zone bouche. SadTalker CPU = qualité supérieure, temps rédhibitoire ici.
- Alternative CPU réaliste sur cette machine : DH_live_mini (39 Mflops/frame annoncés, visage 128) plutôt que SadTalker.
