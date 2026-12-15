---
name: pirenderer-3dmm-reenactment
description: >-
  Control portrait expression and head rotation with PIRenderer disentangled 3DMM parameters for reenactment and editing. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when explicit 3DMM control is needed and licence is verified first. Not for commercial use without licence clearance or impersonation.
---

# PIRenderer — 3DMM Reenactment
## But
Rendu portrait contrôlé par paramètres 3DMM démêlés (ICCV 2021, Ren et al., Peking University/Tencent): édition d'expression/rotation, imitation de mouvement d'une autre personne, et extension audio-driven dans le papier. Réseaux mapping, warping, editing.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence — à vérifier avant tout usage
Aucune licence claire relevée dans le README consulté du dépôt RenYurui/PIRender: traiter comme tous droits réservés, recherche seulement, aucune redistribution ni usage commercial sans autorisation écrite des auteurs. C'est un bloqueur explicite, pas un détail.
## Prérequis réels (README)
- Python 3, PyTorch 1.7.1, CUDA 10.2; conda create -n PIRenderer python=3.6, pytorch=1.7.1 torchvision cudatoolkit=10.2.
- Dataset démo: 514 vidéos de test VoxCeleb via ./scripts/download_demo_dataset.sh ou liens Drive/Baidu du README, dans ./dataset.
- Poids via ./scripts/download_weights.sh ou liens du README, décompressés dans ./result/face.
- Préparation: vidéos croppées façon First-Order preprocessing, coefficients 3DMM extraits avec Deep3DFaceReconstruction, lmdb via scripts/prepare_vox_lmdb.py; DatasetHelper.md décrit extract_kp_videos.py et face_recon_videos.py (--inference_batch_size 100, --epoch=20, --model facerecon dans l'exemple).
## Commandes officielles (reenactment)
```bash
python -m torch.distributed.launch --nproc_per_node=1 --master_port 12345 inference.py --config ./config/face_demo.yaml --name face --no_resume --output_dir ./vox_result/face_reenactment
```
Le README distingue same identity et cross identity avec la même structure de commande; lire la section complète et la config face_demo.yaml pour les chemins source/driving avant lancement.
## Paramètres et contrôle
- Coefficients 3DMM cible: expression, rotation, translation séparés; modifier un groupe à la fois pour garder l'identité.
- --config, --name, --no_resume, --output_dir sont les flags documentés de l'exemple.
- Extraction 3DMM du driving: qualité des landmarks = qualité du reenactment.
## Workflow
1. Bloquer si licence non clarifiée pour l'usage visé.
2. Source nette, driving croppé, coefficients extraits et inspectés.
3. Test same-identity avant cross-identity.
4. Composer en 720p pour évaluation, aucun filigrane ajouté.
## Pièges
- Environnement 2021 (Python 3.6/CUDA 10.2) difficile sur GPU récent.
- Liens Drive/Baidu et mots de passe d'extraction du README: vérifier provenance.
- 3DMM mal extrait: expression figée ou tête qui glisse.
## Critères
Contrôle expression/rotation précis, identité préservée, pas d'artefact d'édition.
## Limites
Licence incertaine, ancien, pipeline 3DMM lourd, pas le choix production par défaut.
## Sources
README RenYurui/PIRender, arXiv 2109.08379, ICCV 2021.
## Dépannage détaillé
- Licence introuvable: arrêt avant usage, autorisation écrite demandée.
- CUDA 10.2 incompatible: machine ancienne ou conteneur, pas de bricolage GPU récent.
- Coefficients 3DMM bruités: landmarks revus, vidéo driving stabilisée.
- Expression figée: groupe expression des coefficients vérifié séparément.
- Tête qui glisse: translation/rotation 3DMM inspectées frame par frame.
- Poids Drive/Baidu: provenance README seulement, intégrité notée.
- Cross-identity décevant: valider same-identity d'abord.
- lmdb corrompu: prepare_vox_lmdb relancé sur données propres.
## Journal de production
- Noter statut licence, config face_demo.yaml, output_dir, extraction 3DMM.
- Archiver coefficients source et cible du test.
## Intégration
- Étude de contrôle 3DMM explicite uniquement.
- Production remplacée par LivePortrait ou diffusion licenciée.
- Aucun export commercial sans clarification écrite.
