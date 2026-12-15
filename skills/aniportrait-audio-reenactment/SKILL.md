---
name: aniportrait-audio-reenactment
description: >-
  SD1.5 diffusion landmarks pipeline: wav2vec audio2mesh plus pose guider, motion module, reference UNet, 512 square output, vid2pose and pose_temp.npy workflows. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when Tencent AniPortrait YAML configs are the chosen stack. Not for lightweight keypoint warping.
---

# AniPortrait
## But
Animation portrait photoréaliste (Tencent Games Zhiji, arXiv 2403.17694): audio + image de référence, ou vidéo pour face reenactment, via landmarks 3D projetés puis diffusion SD1.5 + motion module.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté, voix comprise. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée
Code Apache-2.0 (dépôt Zejun-Yang/AniPortrait). Base Stable Diffusion 1.5 sous OpenRAIL-M et autres poids (wav2vec2, VAE, image encoder): vérifier chaque licence avant commercial; l'Apache-2.0 du code ne couvre pas automatiquement les bases.
## Prérequis réels
- Python >= 3.10, CUDA 11.7 recommandé, pip install -r requirements.txt selon README.
- Poids dans ./pretrained_weights: denoising_unet.pth, reference_unet.pth, pose_guider.pth, motion_module.pth, audio2mesh.pt, plus audio2pose/film selon version; bundle total ~10,3 Go d'après l'inventaire des fichiers HF ZJYang/AniPortrait.
- VRAM: pas de minimum officiel simple; une carte 10 Go est rapportée en OOM dans l'issue #130, viser 24 Go pour reproduire sereinement en fp16 512x512. La mémoire croît avec la longueur malgré la fenêtre glissante 16 frames/overlap 4.
- Sortie documentée 512x512 (-W 512 -H 512): composer ensuite en 720p.
## Commandes officielles
```bash
python -m scripts.audio2vid --config ./configs/prompts/animation_audio.yaml -W 512 -H 512
python -m scripts.vid2vid --config ./configs/prompts/animation_facereenac.yaml -W 512 -H 512
python -m scripts.pose2vid --config ./configs/prompts/animation.yaml -W 512 -H 512
python -m scripts.vid2pose --video_path pose_video_path.mp4
python -m scripts.generate_ref_pose --ref_video ./configs/inference/head_pose_temp/pose_ref_video.mp4 --save_path ./configs/inference/head_pose_temp/pose.npy
```
- -L règle le nombre de frames générées (ex. -L 300) selon README.
- Les YAML configs/prompts/*.yaml listent images de référence, audios et vidéos source: les éditer, pas inventer de flags.
## Modes
- Audio driven: wav2vec2-base-960h, audio2mesh, audio2pose ou templates head_pose_temp si poids audio2pose absent.
- Face reenactment: vidéo source convertie en pose/landmarks, retargeting vers la référence, tolère de grands écarts de pose selon les auteurs.
- Self driven: pose_temp.npy / vidéo de pose prédéfinie.
## Workflow
1. Consentement; référence frontale nette 512+; audio propre ou vidéo conducteur cadrée visage.
2. Test -L court sur phrase difficile; vérifier lèvres et pose.
3. Rendu par segments, même seed/config pour cohérence personnage.
4. Composition 720p, aucun filigrane ajouté, mux audio original.
## Pièges
- Dépôt peu maintenu depuis 2024: épingler les versions, ne pas mettre à jour aveuglément.
- OOM en augmentant -L ou la résolution au-delà de 512.
- Pose template inadaptée: tête qui bouge contre la parole.
- Licences des bases SD1.5/wav2vec à auditer.
## Critères
Identité stable, landmarks suivis sans jitter, lèvres synchrones, fond cohérent.
## Limites
512 natif, diffusion lourde, pas temps réel, français à valider.
## Sources
README Zejun-Yang/AniPortrait, arXiv 2403.17694.
## Dépannage détaillé
- OOM à 10-12 Go: viser 24 Go, -L réduit, 512x512 conservé.
- Pose contre la parole: template head_pose_temp adapté ou audio2pose vérifié.
- Landmarks jitter: vidéo conducteur stabilisée, visage plus grand.
- Identité SD1.5 qui glisse: référence plus nette, segments plus courts.
- Lèvres molles: audio propre, vérifier audio2mesh et wav2vec chargés.
- Poids manquants: liste pretrained_weights complète avant lancement.
- YAML ignoré: chemins configs/prompts exacts, images listées au bon format.
- Lenteur: film_net_fp16 si prévu par la version, sans changer la qualité cible.
## Journal de production
- Noter mode audio/vid2vid/pose2vid, YAML, -W/-H/-L, poids présents.
- Garder pose_temp.npy validé pour réutilisation cohérente.
## Intégration série
- Même référence et même pose template par personnage.
- Segments par phrase, raccords sur silences.
- Upscale 512 vers 720p au montage, pas en génération.
