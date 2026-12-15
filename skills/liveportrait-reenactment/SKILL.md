---
name: liveportrait-reenactment
description: >-
  Animate a still portrait or portrait video with LivePortrait driving video or motion template, stitching and eye/lip retargeting. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when replacing Hedra/AKOOL face animation with local driving-video reenactment. Not for audio-only lip-sync, body animation, or impersonation.
---

# LivePortrait Reenactment
## But
Animer un portrait fixe (ou éditer une vidéo portrait, v2v) à partir d'une vidéo de conduite: pose de tête, expression, yeux et lèvres, avec modules de stitching/retargeting. Alternative locale à Hedra/AKOOL côté visage quand on dispose d'une performance vidéo de référence.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane. Journaliser source, conducteur et autorisation.
## Licence vérifiée
Code et poids LivePortrait: MIT (README Hugging Face KlingTeam/LivePortrait, license: mit; dépôt KwaiVGI/LivePortrait). Piège: les modèles InsightFace bundlés (buffalo_l: 2d106det.onnx, det_10g.onnx) sont non-commerciaux recherche seulement selon le LICENSE du dépôt; pour un usage commercial, les retirer/remplacer par un détecteur sous licence compatible.
## Prérequis réels
- Python 3.9 (conda create -n LivePortrait python==3.9), FFmpeg+ffprobe sur le PATH.
- Linux/Windows: pip install -r requirements.txt; macOS Apple Silicon: requirements_macOS.txt et PYTORCH_ENABLE_MPS_FALLBACK=1 (README: peut-être ~20x plus lent qu'une RTX 4090; Intel non supporté).
- Poids dans pretrained_weights/: liveportrait/base_models/{appearance_feature_extractor,motion_extractor,spade_generator,warping_module}.pth, landmark.onnx, retargeting_models/stitching_retargeting_module.pth, insightface/models/buffalo_l/.
- GPU: le README ne fixe pas de VRAM minimale; table officielle RTX 4090 torch.compile: ~14,77 ms/frame cumulés (0,82+0,84+7,59+5,21+0,31), ~130M paramètres. Ne pas promettre un seuil VRAM non documenté; tester sur la carte cible.
## Entrées
- Source: image portrait nette, visage frontal neutre de préférence, ou vidéo portrait pour v2v.
- Driving: vidéo 1:1 recommandée (512x512 ou 256x256), centrée tête, peu de mouvement d'épaules, première frame frontale expression neutre; ou template .pkl auto-généré (confidentialité/vitesse).
## Commandes (doc officielle)
```bash
python inference.py
python inference.py -s assets/examples/source/s9.jpg -d assets/examples/driving/d0.mp4
python inference.py -s assets/examples/source/s13.mp4 -d assets/examples/driving/d0.mp4
python inference.py -s source.jpg -d driving.mp4 --flag_crop_driving_video
python inference.py -h
python app.py
python app.py --flag_do_torch_compile
```
Sortie par défaut exemple: animations/s6--d0_concat.mp4 (driving + source + résultat concaténés).
## Paramètres à régler
- --flag_crop_driving_video si driving non carré; ajuster --scale_crop_driving_video et --vy_ratio_crop_driving_video si le crop auto coupe menton/front.
- --flag_do_torch_compile: Linux+NVIDIA seulement (README: non supporté Windows/macOS), ~1 min d'optimisation puis 20-30% plus rapide selon README.
- Retargeting yeux/lèvres via l'interface Gradio (app.py, --server_port/--share/--server_name) plutôt qu'inventer des flags CLI.
- Audio: LivePortrait officiel est driving-vidéo/template; la concaténation audio+vidéo existe dans le changelog 2024-07-10, mais ce n'est pas un modèle audio-to-lips. Pour parole depuis audio seul, préférer Hallo/EchoMimic/AniPortrait.
## Workflow 720p sans filigrane ajouté
1. Vérifier consentement et cohérence personnage (même visage, coiffure, tenue source).
2. Pré-cropper source et driving en carré tête; première frame neutre.
3. Lancer un test court 5 s, contrôler dents, yeux, bord de stitching, fond.
4. Générer, puis composer en 720x1280 (vertical) ou 1280x720 sans upscale agressif du visage; ne pas ajouter de filigrane.
5. Muxer l'audio final séparément si besoin et vérifier synchro bouche/parole frame par frame.
## Pièges
- Épaules qui bougent fort: déformation du cou/torse.
- Driving première frame non neutre: expression de base décalée.
- Half precision: si artefact type boîte noire sur certaines machines, consulter --help de la version installée avant d'utiliser un flag de désactivation.
- Ne pas confondre licence MIT du code et licence InsightFace.
## Critères d'acceptation
Identité stable, pas de seam visible au menton, clignements naturels, lèvres synchrones avec le driving, fond immobile, export 720p propre.
## Limites
Pas de génération corporelle, pas de texte-à-parole intégré, qualité dépendante du crop; rotations extrêmes et occlusions dégradent le warping.
## Sources
README officiel KwaiVGI/LivePortrait (miroir HF KlingTeam/LivePortrait), arXiv 2407.03168.
## Dépannage détaillé
- Visage non détecté: source plus frontale, contraste augmenté, seuil de détection de la config.
- Bouche qui ne suit pas: driving première frame neutre, crop plus serré sur la tête.
- Yeux figés: vérifier le retargeting yeux dans Gradio, driving avec clignements visibles.
- Seam au menton: source avec cou visible, stitching activé, fond uniforme.
- Fond qui respire: driving épaules immobiles, recrop 1:1 plus large.
- Template .pkl incompatible: régénérer avec la même version du dépôt.
- Sortie concaténée non voulue: extraire le segment résultat au montage, garder driving/source en référence QC.
- Couleur décalée: comparer source et sortie sur mire peau, corriger en étalonnage léger.
## Journal de production
- Noter commit du dépôt, poids utilisés, crop driving, échelle et offset verticaux.
- Archiver le template .pkl plutôt que la vidéo conducteur si confidentialité requise.
- Conserver le test 5 s validé avant le rendu long.
## Intégration série
- Même source pour tous les épisodes, driving par réplique.
- Mux voix finale après validation bouche, jamais avant.
- Sous-titres et écrits à l'écran ajoutés au montage, pas par le modèle.
