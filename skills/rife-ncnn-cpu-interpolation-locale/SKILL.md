---
name: rife-ncnn-cpu-interpolation-locale
description: "Use when: fluidifier ou doubler le fps d'un clip (24→48, ralenti propre) LOCALEMENT sur cette machine sans GPU avec RIFE ncnn en CPU pur ou RIFE ONNX, mesures et limites connues. Not for: génération vidéo IA, upscale, ou interpolation à travers un changement de plan."
---

# RIFE CPU local — interpolation sans GPU (installé et testé 13 déc. 2026)

Registre : `~/workspace/tools/REGISTRE-OUTILS.md` §19, détail
`~/workspace/tools/interpolation-cpu/README.md`, preuves `tests/`.
Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU/Vulkan. 720p max, aucun
filigrane, aucun compte.

## Voie n°1 qualité : RIFE v4.6 ncnn CPU (MIT, 20 Mo)

```bash
~/workspace/tools/interpolation-cpu/interpolate-rife-ncnn.sh entree.mp4 sortie.mp4
# interne : frames PNG -> rife-ncnn/rife-ncnn-vulkan -g -1 -j 1:4:1 -m rife-v4.6 -> ffmpeg fps x2
```

- ⚠️ Affiche `vkCreateInstance failed -9` (aucun Vulkan) mais le CPU prend le
  relais, exit 0, sortie correcte prouvée. Ne pas conclure à un échec.
- Mesuré : 640×360 2 s 24→48 en 15,8 s ; 720×1280 ≈1,3 s/frame interpolée,
  RSS ≤0,94 Go. Pub 30 s 720×1280 x2 ≈ 15 min.
- Contours les plus propres sur vidéo naturelle/anime ; PSNR mire graphique
  28,4 dB (la mire favorise DIS, voir skill opencv-dis).

## Voie n°2 : RIFE 4.26 ONNX CPU (poids MIT, 22 Mo)

```bash
~/workspace/tools/venv-image/bin/python ~/workspace/tools/interpolation-cpu/interpolate-rife-onnx.py in.mp4 out.mp4
```

- Lent : 640×360 2 s en 48,7 s ; 720×1280 ~5,5 s/frame, RSS 1,17 Go.
  Réserver aux très courts clips. RIFE 4.17 lite testé plus lent : purgé.

## Règles

- Couper aux changements de plan AVANT d'interpoler (sinon fondu fantôme).
- Ralenti 0,5× propre : interpoler x2 puis `ffmpeg -vf setpts=2*PTS -r <fps x2>`
  (audio : atempo=0.5 ou musique remplacée).
- Audio non recopié par les wrappers : remuxer (durée inchangée en x2).
- Écartés prouvés ici : Practical-RIFE PyTorch (python ≤3.11, torch à
  dupliquer, poids Google Drive), FILM (TensorFlow 2.6.2, python ≤3.9, GPU),
  VapourSynth mvtools (plugin absent, fftw3f/autotools absents).
- Vérifier le résultat frame par frame sur mains, texte, liquides, bords.

## Workflow complet pub / clip IA

1. Identifier fps, résolution, coupes : `ffprobe` puis détection de plans
   (`ffmpeg -vf "select='gt(scene,0.4)',showinfo"` ou inspection manuelle).
2. Découper aux plans, interpoler chaque plan séparément, recoller.
3. Fluidification simple : x2 en gardant la durée, remuxer l'audio d'origine.
4. Ralenti : x2 puis setpts, décider audio (atempo, musique, silence).
5. QA : extraire 3 frames interpolées (début/milieu/fin), zoomer mains,
   texte, bords d'objets ; comparer à la source côte à côte.
6. Export final 720×1280 H.264 CRF 16-20, loudnorm si voix, aucun filigrane.

## Dépannage

- `vkCreateInstance failed -9` répété : normal ici, pas un échec si la sortie
  existe et le code retour est 0 ; vérifier le nombre de frames doublé.
- Sortie identique à l'entrée : mauvais dossier modèle, repasser `-m` explicite.
- Fondu entre deux plans : coupe non détectée, re-découper plus fin.
- RAM qui grimpe en 720×1280 : fermer les autres rendus, `-j 1:2:1`.
- Texte qui ondule : ne pas interpoler le plan texte, le régénérer en motion
  programmatique par-dessus le fond fluidifié.
- Anime : modèle v4.6 généraliste correct ; pas de modèle anime installé ici.

## Checklist avant livraison

- Source, fps d'entrée et fps de sortie notés dans le rapport de rendu.
- Coupes de plan traitées séparément, aucune interpolation à travers un cut.
- Trois frames interpolées inspectées en zoom, artefacts décrits honnêtement.
- Durée finale vérifiée par ffprobe, audio présent et synchronisé.
- Résolution 720p maximum, aucun filigrane, aucun texte déformé ou débordant.
- Temps de rendu et méthode annoncés sans extrapolation présentée comme mesure.
- Fichier final relu sur téléphone ou à défaut frames début/milieu/fin vérifiées.
- Prix, noms et numéros relus contre la source utilisateur, jamais inventés.
- Si la qualité est insuffisante, le dire et proposer la voie supérieure locale.
- Conserver la source intacte ; ne jamais écraser l'original par le rendu.
- Nommer le fichier avec méthode et fps pour retrouver la recette plus tard.
- Archiver la commande exacte utilisée dans le dossier du projet concerné.
