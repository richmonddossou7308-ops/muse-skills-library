---
name: echomimic-v3-flash
description: >-
  Animate a reference image with EchoMimicV3 Flash from audio and text prompt, 8-step generation up to 768x768 in 12G VRAM per upstream. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when Apache-2.0 audio-driven portrait or half-body animation is needed. Not for driving-video reenactment or impersonation.
---

# EchoMimicV3 Flash
## But
Animation humaine audio-driven 1.3B paramètres (Ant Group, Alipay Terminal Technology): image de référence + audio + prompt texte, portrait ou demi-corps, variante Flash 8 steps sans masque visage requis, jusqu'à 768x768 selon mise à jour upstream 2026-01-22.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté, voix comprise. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée
Apache-2.0 pour code et modèles EchoMimicV3 selon README/LICENSE du dépôt antgroup/echomimic_v3. Ne pas confondre avec EchoMimic V2, dont le README visait la recherche académique et dont la carte modèle ne nommait pas de licence dans les vérifications consultées.
## Prérequis réels
- Python 3.10 ou 3.11, CUDA >= 12.1, conda + requirements.txt selon README.
- Environnements testés upstream: CentOS 7.2/Ubuntu 22.04; GPU A100 80G, RTX 4090D 24G, V100 16G pour la famille; Flash/Gradio annoncés 12G VRAM, ComfyUI communautaire 16G.
- Poids: EchoMimicV3/Flash via Hugging Face BadToBest/EchoMimicV3, base Wan2.1-Fun-V1.1-1.3B-InP, wav2vec2-base-960h et chinese-wav2vec2-base selon README; vérifier les chemins exacts dans config/config.yaml de la copie installée.
- Entrées scripts: app.py, app_mm.py (Gradio multimodal, voie 12G documentée), infer_flash.py, infer_preview.py, run_flash.sh.
## Commandes documentées
```bash
conda create -n echomimic_v3 python=3.10
pip install -r requirements.txt
bash run_flash.sh
python infer_preview.py
python app_mm.py
```
Lire run_flash.sh et config/config.yaml avant lancement: les chemins d'image/audio/prompt y sont définis, ne pas inventer de flags CLI.
## Paramètres réels (tips upstream)
- Audio CFG optimal 2-3: augmenter pour meilleure synchro labiale, baisser pour qualité visuelle.
- Text CFG optimal 4-6: augmenter pour suivre le prompt, baisser pour qualité visuelle.
- TeaCache --teacache_thresh optimal 0-0.1 selon README.
- Steps: 5 pour talking head, 15-25 pour talking body dans les tips; Flash vise 8 steps.
- Vidéo longue: au-delà de 138 frames, utiliser Long Video CFG selon README; segmenter proprement plutôt que forcer.
- partial_video_length et CFG phase-aware: leviers qualité/VRAM documentés, à régler dans la config.
## Workflow 720p
1. Consentement; image de référence nette, cadrage portrait ou demi-corps cohérent avec le prompt.
2. Prompt décrivant scène/gestes sans changer l'identité (même personnage, même tenue).
3. Test Flash court, régler Audio CFG puis Text CFG, un à la fois.
4. Générer en 768x768 max documenté puis composer en 720p; aucun filigrane ajouté.
5. Contrôler mains si demi-corps, dents, et dérive d'identité en fin de segment.
## Pièges
- Poids sous namespace BadToBest: vérifier la source Hugging Face/ModelScope exacte du README.
- Prompt qui réinvente le personnage: perte de cohérence.
- Audio CFG trop haut: bouche crispée; trop bas: lèvres en retard.
- Longue durée sans Long Video CFG: dégradation temporelle.
## Critères
Lipsync net, gestes plausibles, identité stable, pas de flicker de fond.
## Limites
Pas de driving vidéo, diffusion plus lourde que LivePortrait, français à tester (encodeurs wav2vec listés).
## Sources
README antgroup/echomimic_v3, arXiv 2507.03905.
## Dépannage détaillé
- Lipsync faible: Audio CFG vers 3, audio sans musique dominante.
- Visage crispé: Audio CFG vers 2, steps Flash conservés.
- Prompt ignoré: Text CFG vers 6, prompt plus concret et court.
- Qualité visuelle en baisse: Text CFG vers 4, TeaCache thresh plus bas.
- Mains déformées en demi-corps: cadrage portrait, prompt gestes simples.
- Dérive après 138 frames: Long Video CFG ou segmentation par phrases.
- OOM malgré 12G annoncé: app_mm.py, partial_video_length réduit, 768 max.
- Poids non trouvés: chemins config.yaml alignés sur BadToBest/EchoMimicV3.
## Journal de production
- Noter variante Flash/preview, CFG audio/texte, steps, TeaCache, prompt exact.
- Archiver image référence et audio maître.
## Intégration série
- Prompt d'identité figé, seule la scène change si nécessaire.
- Même cadrage portrait pour éviter les sauts de personnage.
- Composition 720p depuis 768x768 sans recadrage du menton.
