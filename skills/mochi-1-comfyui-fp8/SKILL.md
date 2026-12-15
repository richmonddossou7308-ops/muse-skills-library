# Mochi 1 dans ComfyUI en FP8

## Pourquoi ce chemin
- Genmo indique que ComfyUI optimise Mochi sous 20 Go VRAM, contre environ 60 Go pour son implémentation d'origine.
- C'est le chemin réaliste sur RTX 4090 ou 3090 24 Go ; 16 Go possible avec offload, 12 Go limite.
- Support natif ComfyUI depuis novembre 2024, variantes BF16 et FP8.

## Fichiers FP8 et tailles mesurées
- mochi_preview_fp8_scaled.safetensors : environ 10,03 Go, dans models/diffusion_models.
- t5xxl_fp8_e4m3fn_scaled.safetensors : environ 5,16 Go, dans models/text_encoders (anciennement clip).
- mochi_vae.safetensors : environ 0,92 Go, dans models/vae.
- Total téléchargé : environ 16,1 Go, contre environ 30,8 Go pour le pack BF16 complet.
- Source des packs : Comfy-Org/mochi_preview_repackaged sur Hugging Face, licence apache-2.0 annoncée.
- Toujours vérifier la taille et le hash affichés avant de lancer un gros téléchargement sur connexion lente.

## Prérequis machine
- GPU NVIDIA 24 Go recommandé, 16 Go minimum pratique avec offload, 12 Go seulement en acceptant lenteur et échecs possibles.
- RAM 32 Go minimum, 64 Go confortable ; les poids transitent par la RAM système.
- Disque 50 Go libres pour poids, cache et sorties.
- ComfyUI à jour, torch CUDA fourni par le build portable ou l'environnement choisi.
- Aucun GPU égale aucun lancement : ComfyUI CPU ne rendra pas Mochi utilisable.

## Workflow type
- UNETLoader : charger le DiT FP8 scaled.
- CLIPLoader type mochi : charger T5-XXL FP8 scaled.
- VAELoader : charger mochi_vae.safetensors, jamais un VAE Stable Diffusion.
- CLIPTextEncode : prompt anglais détaillé, un sujet principal, action claire.
- EmptyMochiLatentVideo : 848x480, longueur 85 frames pour commencer, 163 au maximum utile.
- KSampler : environ 50 steps, cfg 4.5, seed fixe pour comparer les réglages.
- VAEDecode tiled si pic mémoire au décodage, tuile 128 puis 64 en cas d'OOM.
- SaveAnimatedWEBP ou export MP4 30 fps selon le noeud vidéo installé.

## Réglages qui évitent les échecs
- Commencer à 49 ou 85 frames avant de viser 163 frames et 5,4 s.
- Baisser la tuile VAE avant de baisser la résolution : le pic est souvent au décodage.
- Fermer les autres applications GPU ; 24 Go se remplissent vite avec navigateur et ComfyUI.
- Seed fixe et prompt inchangé pour mesurer l'effet d'un seul réglage à la fois.
- FP8 perd un peu de qualité face au BF16 : acceptable pour réseaux sociaux après upscale, à signaler honnêtement.

## Sortie conforme aux règles utilisateur
- Natif 480p paysage, aucun filigrane, Apache-2.0.
- Upscale final vers 720p après validation du mouvement ; ne jamais présenter le 480p natif comme du 720p natif.
- Vertical : recadrage centre ou suivi du sujet, pas d'étirement.
- Contrôler mains, visages, texte éventuel et déformations avant livraison.

## Limites à annoncer
- Text-to-video seulement : pas de photo de départ officielle, donc pas de personnage imposé par image.
- Style photoréaliste favorisé ; animation et anime faibles selon Genmo.
- Temps de génération de plusieurs minutes par clip sur carte grand public : pas de l'instantané illimité.

## Sources
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md
- https://education.civitai.com/civitais-quickstart-guide-to-mochi-1-text2video/
- https://codersera.com/blog/run-mochi-1-on-windows-step-by-step-guide/

## Journal de session à tenir
- Noter version ComfyUI, nom exact des trois fichiers et leurs tailles.
- Noter VRAM de pointe observée pendant sampling puis décodage.
- Noter durée réelle par clip de 85 et de 163 frames.
- Garder le workflow JSON validé avec le projet client.
- Sauvegarder seed et prompt de la prise retenue.
- Signaler tout OOM avec l'étape exacte où il survient.
- Comparer FP8 et BF16 sur le même seed si 32 Go deviennent disponibles.
- Archiver la sortie 480p brute avant upscale 720p.
