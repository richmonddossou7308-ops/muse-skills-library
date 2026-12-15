---
name: first-order-motion-model-fomm
description: >-
  Animate a source image with FOMM first-order keypoint motion transfer from a driving video (vox-256). Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when a lightweight MIT baseline for face reenactment is needed. Not for audio-driven speech, high-resolution production, or impersonation.
---

# First Order Motion Model (FOMM)
## But
Transférer le mouvement d'une vidéo de conduite vers une image source via points-clés appris et jacobiens locaux (NeurIPS 2019, Siarohin et al.). Baseline légère et historique de la réanimation, ancêtre de LivePortrait/TPSMM.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée
MIT (dépôt AliaksandrSiarohin/first-order-model). Checkpoints hébergés Google Drive/Yandex selon README; vérifier les droits des données source/driving séparément.
## Prérequis réels
- Python3, pip install -r requirements.txt du dépôt.
- Checkpoint adapté au domaine: config/vox-256.yaml + vox-cpk.pth.tar pour visages VoxCeleb; autres configs par dataset (taichi-256, etc.).
- Sortie native 256x256 pour vox-256: ce n'est pas du 720p natif; prévoir upscale/composition prudente.
- README entraînement: PyTorch 1.0.0 important pour entraîner (warping bilinéaire); ne pas confondre avec l'inférence démo. Batch vox-256 tuné pour 2 ou 4 Titan-X selon README/config: l'entraînement est lourd, l'inférence démo est le cas d'usage ici.
- crop-video.py / face-alignment: bibliothèque face-alignment requise pour le script de crop selon README, à installer séparément.
## Commande officielle
```bash
python demo.py --config config/vox-256.yaml --driving_video driving.mp4 --source_image source.png --checkpoint vox-cpk.pth.tar --result_video result.mp4 --relative --adapt_scale
```
Docker officiel possible: docker build -t first-order-model . puis docker run --gpus all avec volume, mêmes arguments demo.py (Docker 19.03+ et nvidia-docker selon README).
## Paramètres clés
- --relative: transférer le mouvement relatif plutôt que les positions absolues; indispensable en cross-identity pour ne pas transplanter la géométrie du conducteur.
- --adapt_scale: adapter l'échelle du mouvement à la taille du visage source.
- --find_best_frame (si présent dans la version): choisir la frame driving la plus proche de la pose source; vérifier demo.py --help.
- Mode absolu: seulement si source et driving partagent pose/échelle; README avertit que la forme indésirable peut être transférée.
## Workflow
1. Consentement + source carrée visage centré, expression neutre.
2. Driving carré visage centré, même cadrage approximatif, fond simple.
3. Test 5 s avec --relative --adapt_scale; comparer sans adapt_scale si amplitude trop faible/forte.
4. Composer le 256x256 dans un cadre 720p (fond flou assorti ou upscale vidéo dédié), sans prétendre du détail natif; aucun filigrane ajouté.
5. Contrôler identité: si le visage devient celui du conducteur, c'est le mode absolu ou un mauvais checkpoint.
## Pièges
- Oublier --relative: dérive d'identité classique.
- Mélanger config et checkpoint de datasets différents.
- Attendre des dents/langue détaillées en 256x256.
- Grandes rotations: trous d'occlusion, fond étiré.
## Critères
Mouvement fidèle, identité source préservée, pas de flicker majeur, cadrage stable.
## Limites
Résolution faible, pas d'audio, pas de retargeting yeux/lèvres séparé, ancienneté des dépendances.
## Quand préférer autre chose
LivePortrait pour qualité/stitching; TPSMM pour grandes différences de pose; Hallo/EchoMimic pour audio.
## Sources
README officiel AliaksandrSiarohin/first-order-model.
## Dépannage détaillé
- Identité du conducteur qui apparaît: ajouter --relative, vérifier le checkpoint vox.
- Mouvement trop ample: --adapt_scale, driving plus proche en échelle.
- Mouvement trop faible: retirer adapt_scale sur un test comparatif.
- Fond étiré: source fond simple, tête moins proche des bords.
- Bouche floue: limite 256, plan plus large au montage plutôt que gros plan.
- Erreur checkpoint: config et .pth.tar du même dataset.
- Crop qui échoue: face-alignment installé, visage visible première frame.
- Flicker: driving stabilisé, pas de changement d'exposition.
## Journal de production
- Noter config, checkpoint, flags relative/adapt_scale, taille source.
- Garder la paire source/driving du test validé.
## Intégration série
- Réserver FOMM aux plans courts ou démonstrations légères.
- Préférer LivePortrait dès que le gros plan bouche compte.
- Composer en 720p avec fond assorti, sans netteté artificielle excessive.
