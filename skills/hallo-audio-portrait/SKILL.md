---
name: hallo-audio-portrait
description: >-
  Generate a talking portrait from one source image and driving speech audio with Hallo hierarchical pose/face/lip control. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when audio must drive lips, expression and pose without a driving video. Not for video reenactment or impersonation.
---

# Hallo — Audio-Driven Portrait
## But
Synthèse hiérarchique audio-driven (Fudan Generative Vision, 2024): une image source + un audio de parole produisent un portrait animé, avec poids séparés pose/visage/lèvres. Remplace Hedra/AKOOL quand l'entrée est l'audio, pas une vidéo de conduite.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté, voix comprise. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée
MIT pour le dépôt fudan-generative-vision/hallo (licence GitHub du dépôt). Vérifier séparément les licences des modèles de base téléchargés (ex. Stable Diffusion 1.5, wav2vec) avant usage commercial.
## Prérequis réels
- Système documenté: Ubuntu 20.04/22.04, CUDA 12.1; GPU testé A100 selon README/résumés du dépôt. Ne pas promettre une VRAM minimale non publiée dans le README consulté; prévoir une carte type A100/24 Go+ et mesurer.
- Poids prétraînés via Hugging Face du projet + composants externes listés dans le README d'installation.
- Entrée image: carrée, visage de face occupant environ 50-70% du cadre, rotation inférieure à 30 degrés.
- Entrée audio: WAV, voix anglaise claire selon README (musique de fond acceptable); pour du français, tester et ne pas garantir la synchro labiale.
## Commande officielle
```bash
python scripts/inference.py --source_image examples/reference_images/1.jpg --driving_audio examples/driving_audios/1.wav
python scripts/inference.py --help
```
## Paramètres réels (scripts/inference.py)
- -c/--config: fichier de configuration d'inférence.
- --source_image, --driving_audio, --output (défaut documenté .cache/output.mp4 dans les résumés du README).
- --pose_weight: poids du mouvement de pose.
- --face_weight: poids de l'expression faciale.
- --lip_weight: poids du mouvement des lèvres.
- --face_expand_ratio: ratio d'expansion de la région visage.
## Réglages pratiques
1. Commencer aux valeurs par défaut de la config; ne changer qu'un poids à la fois.
2. Lèvres molles: augmenter lip_weight par petits pas; bouche sur-articulée: le baisser.
3. Tête figée: augmenter pose_weight; tête instable/identité qui flotte: le baisser.
4. Expression excessive: baisser face_weight avant de toucher aux lèvres.
5. Tester 5 s de parole avec plosives (p/b/m) et voyelles ouvertes avant le rendu long.
## Workflow 720p
1. Consentement image+voix; source carrée nette, fond simple.
2. Audio WAV propre, niveau constant, silences courts.
3. Rendu test, contrôle synchro et identité, puis rendu complet par segments si mémoire limitée.
4. Composer/upscaler prudemment en 720x1280 ou 1280x720, aucun filigrane ajouté, mux audio original.
## Pièges
- Visage trop petit ou de profil: détection/alignement instables.
- Audio non anglais ou bruité: lipsync dégradé.
- Poids pose/face/lip extrêmes: distorsion, pas plus de réalisme.
- Confondre Hallo (audio) et Hallo2 (longue durée/haute résolution, scripts inference_long.py/video_sr.py) ou Hallo3: vérifier le dépôt exact.
## Critères
Synchro labiale lisible en muet, expression cohérente, pose naturelle, identité stable sur toute la durée.
## Limites
Diffusion: coût GPU, risque de flicker, français non garanti par la doc, pas de driving vidéo.
## Sources
README officiel fudan-generative-vision/hallo.
## Dépannage détaillé
- Lèvres en retard: lip_weight augmenté par pas, audio WAV sans écho.
- Bouche trop ouverte: lip_weight baissé, vérifier le niveau audio.
- Tête qui flotte: pose_weight baissé, source plus centrée.
- Expression figée: face_weight augmenté prudemment.
- Identité qui dérive: face_expand_ratio revu, source 50-70% visage.
- Français mal synchronisé: test plosives, sinon modèle documenté multilingue ou driving vidéo.
- OOM: segments plus courts, résolution de config réduite, carte A100.
- Sortie introuvable: --output explicite plutôt que défaut .cache.
## Journal de production
- Noter config, trois poids, face_expand_ratio, durée audio.
- Conserver le WAV maître et le test validé.
## Intégration série
- Même source et mêmes poids pour toutes les répliques.
- Découper par phrases pour garder la synchro et la mémoire.
- Sous-titres au montage après validation muette.
