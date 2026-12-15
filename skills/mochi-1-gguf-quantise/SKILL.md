# Mochi 1 GGUF quantifié communautaire

## Statut : communautaire, pas officiel
- Genmo ne publie pas de GGUF officiel ; les builds viennent de la communauté, notamment Kijai via ComfyUI-MochiWrapper et calcuis sur Hugging Face.
- Licence des poids d'origine Apache-2.0 ; vérifier la licence et les notices de chaque dépôt communautaire avant usage commercial.
- Qualité inférieure au BF16/FP8, surtout Q3/Q4 : artefacts, mouvement et détails dégradés.

## Tailles mesurées du plus petit build complet
- mochi-q3_k_m.gguf : 4,31 Go pour le DiT quantifié.
- t5xxl_fp16-q4_0.gguf : 2,90 Go pour l'encodeur T5-XXL quantifié.
- mochi_vae_fp8_e4m3fn.safetensors : 0,46 Go pour le VAE.
- Total : 7,67 Go de poids, avant activations, cache et sorties.
- Variantes Kijai citées par Civitai : GGUF Q4_0 V1, Q4_0 V2 et Q8_0, via Hugging Face.
- Q8_0 vise plutôt 16 Go VRAM et plus ; Q4_0 vise 8 à 12 Go VRAM avec tiling et offload lourd.

## Exigences réelles malgré la petite taille
- GPU NVIDIA reste requis en pratique : les noeuds GGUF ComfyUI déquantifient et calculent sur CUDA.
- RAM système 32 Go recommandée ; l'offload déplace le problème vers la RAM, il ne le supprime pas.
- Sur une machine 7,8 Go RAM sans GPU, 7,67 Go de poids seuls dépassent déjà la mémoire libre : impossible, prouvé par l'arithmétique.
- Aucune mesure publiée ne transforme ce build en solution CPU 4 coeurs utilisable ; ne pas le promettre.
- Vitesse : plusieurs minutes à beaucoup plus par clip selon carte, frames et offload.

## Installation type sur machine GPU adaptée
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/kijai/ComfyUI-MochiWrapper
cd ../..
python main.py --listen 127.0.0.1 --port 8188
```
- Placer les GGUF dans les dossiers indiqués par le wrapper, le VAE dans models/vae.
- Charger le workflow d'exemple du wrapper plutôt que reconstruire les noeuds de mémoire.
- Commencer 848x480, 49 frames, puis monter vers 85 et 163 si la VRAM tient.
- Activer tiling spatial et offload dès 12 Go VRAM ou moins.

## Choix de quantification
- 24 Go VRAM : préférer FP8 ComfyUI natif, meilleur rapport qualité simplicité.
- 16 Go VRAM : Q8_0 ou FP8 avec offload, comparer sur le même seed.
- 12 Go VRAM : Q4_0, clips courts, patience, échecs OOM possibles au décodage.
- 8 Go VRAM : expérimental seulement, ne pas vendre comme fiable.
- Sans GPU ou RAM sous 16 Go : arrêter, choisir un modèle plus petit ou un service hébergé gratuit sans filigrane.

## Sortie et règles utilisateur
- Toujours 480p natif, 30 fps, environ 5,4 s maximum utile, sans filigrane.
- Upscale vers 720p seulement après validation ; la quantification rend l'upscale plus visible, vérifier les visages.
- Text-to-video uniquement : pas d'image de départ, pas de personnage verrouillé.
- Annoncer la perte qualité GGUF avant de livrer une pub client.

## Sources communautaires à revérifier avant usage
- https://education.civitai.com/civitais-quickstart-guide-to-mochi-1-text2video/
- https://modelfit.io/video/mochi-1/gguf/
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md

## Tests d'acceptation avant usage client
- Même prompt et même seed en Q4, Q8 et FP8 si le matériel le permet.
- Comparer visages, mains, texte et stabilité temporelle à 100 pour cent.
- Mesurer VRAM de pointe et durée sur 85 frames, pas sur un mini test.
- Vérifier que le wrapper charge bien le VAE Mochi, pas un VAE générique.
- Contrôler l'absence de filigrane et la licence du dépôt GGUF utilisé.
- Refuser le build si les déformations dépassent celles du FP8 de référence.
- Documenter la quantification exacte dans le livrable interne.
- Ne jamais présenter un clip Q3 comme qualité officielle Genmo.
