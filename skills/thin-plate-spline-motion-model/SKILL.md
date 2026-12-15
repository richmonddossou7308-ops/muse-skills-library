---
name: thin-plate-spline-motion-model
description: >-
  Animate a source image with TPSMM thin-plate spline warping from a driving video, stronger on large pose gaps than FOMM. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when driving pose differs strongly from the source portrait. Not for audio-only speech or impersonation.
---

# Thin-Plate Spline Motion Model (TPSMM)
## But
Animation d'image par warping thin-plate spline (CVPR 2022, Zhao et al., arXiv 2203.14367): meilleure gestion des grandes différences de pose source/driving que FOMM, code basé sur FOMM et MRAA selon README.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée
MIT (badge et fichier LICENSE du dépôt yoyo-nb/Thin-Plate-Spline-Motion-Model).
## Prérequis réels
- Python3, recommandé Python 3.9 selon README.
- Checkpoint par domaine, ex. checkpoints/vox.pth.tar avec config/vox-256.yaml pour visages.
- Poids via liens du README (Google Drive/Yandex/Baidu; Tsinghua Cloud barré dans le README consulté): vérifier provenance et intégrité, ne jamais exécuter un checkpoint inconnu sans confiance.
- GPU CUDA recommandé pour demo.py (CUDA_VISIBLE_DEVICES=0 dans l'exemple officiel); le README ne publie pas de VRAM minimale, ne pas en inventer.
- Résolution vox-256: 256x256 natif, même contrainte 720p que FOMM.
## Commande officielle
```bash
CUDA_VISIBLE_DEVICES=0 python demo.py --config config/vox-256.yaml --checkpoint checkpoints/vox.pth.tar --source_image ./source.jpg --driving_video ./driving.mp4
```
Variantes documentées dans la communauté/README: demo.ipynb, Hugging Face Spaces, Replicate, Colab; pour un usage local reproductible, préférer demo.py et noter la version du dépôt.
## Paramètres et choix
- --config doit correspondre au checkpoint (vox-256 avec vox.pth.tar).
- --source_image / --driving_video: carrés, visage centré; driving 1:1.
- Options type --find_best_frame / --result_video: vérifier python demo.py --help de la copie installée avant usage, car les forks divergent.
- Entraînement (hors périmètre par défaut): CUDA_VISIBLE_DEVICES=0,1 python run.py --config config/dataset_name.yaml --device_ids 0,1; papier entraîné 100 epochs pour comparaison équitable selon README.
## Workflow
1. Consentement, source neutre nette, driving même échelle de tête.
2. Test court sur le passage de pose le plus extrême, pas seulement le début.
3. Comparer FOMM vs TPSMM sur la même paire si l'identité dérive.
4. Composer en 720p sans upscale mensonger; fond assorti, aucun filigrane ajouté.
5. Vérifier bouche/yeux aux frames de rotation maximale.
## Pièges
- Checkpoint/config incompatibles: artefacts ou erreur de shapes.
- Driving non carré: étirement du warping.
- Fond détaillé derrière la tête: smearing lors des grandes poses.
- Forks Windows/Replicate: paramètres et licences des poids peuvent différer du dépôt officiel.
## Critères
Pose suivie sans effondrement du visage, identité stable, bords de tête propres, temporalité régulière.
## Limites
256x256, pas d'audio, pas de stitching moderne type LivePortrait, dépendances anciennes.
## Sources
README officiel yoyo-nb/Thin-Plate-Spline-Motion-Model, CVPR 2022.
## Dépannage détaillé
- Warping qui plie le front: driving moins extrême, source plus frontale.
- Menton déformé en rotation: tester find_best_frame si disponible dans la copie.
- Artefacts de fond: fond uniforme, marge autour de la tête.
- Bouche décalée: échelle de tête source/driving harmonisée.
- Erreur de shapes: config vox-256 avec checkpoint vox uniquement.
- Résultat pire que FOMM: comparer sur même paire, garder le meilleur mesuré.
- Poids introuvables: liens README officiels seulement, pas de miroir inconnu.
- Lenteur: réduire la durée de test, vérifier CUDA_VISIBLE_DEVICES.
## Journal de production
- Noter commit, checkpoint, config, options demo.py réellement utilisées.
- Archiver la frame de pose extrême validée.
## Intégration série
- Utile en plan de secours quand la pose driving est très différente.
- Même composition 720p que FOMM pour cohérence visuelle.
- Ne pas mélanger TPSMM et LivePortrait dans un même plan continu.
