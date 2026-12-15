# Mochi 1 via Diffusers sur GPU

## Prérequis chiffrés, non négociables
- GPU NVIDIA CUDA : 22 Go VRAM minimum en variante bf16, 42 Go en pleine précision.
- Décodage 163 frames en pleine précision : 70 Go VRAM ; sinon décoder en bf16 ou réduire les frames.
- RAM système : 32 Go minimum, 64 Go recommandés pour charger T5-XXL et le DiT.
- Disque : environ 40 Go pour la variante bf16 complète, 51,5 Go pour l'ensemble pleine précision.
- Python 3.11 ou 3.12, torch CUDA, diffusers récent avec MochiPipeline, accelerate, transformers.
- Aucun mode CPU officiel : sans GPU, arrêter et le dire, ne pas lancer de téléchargement.

## Installation sur la machine GPU uniquement
```bash
python3 -m venv .venv-mochi
source .venv-mochi/bin/activate
pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cu124
pip install diffusers transformers accelerate safetensors imageio imageio-ffmpeg
nvidia-smi
```
- Vérifier dans nvidia-smi la VRAM libre réelle avant tout téléchargement de poids.
- Ne jamais installer cet environnement sur la machine Muse sans GPU.

## Génération bf16, chemin 22 Go
```python
import torch
from diffusers import MochiPipeline
from diffusers.utils import export_to_video

pipe = MochiPipeline.from_pretrained(
    "genmo/mochi-1-preview",
    variant="bf16",
    torch_dtype=torch.bfloat16,
)
pipe.enable_model_cpu_offload()
frames = pipe(
    prompt="A woman in a red dress walks through a sunny market in Cotonou, camera tracking beside her, photorealistic motion",
    num_frames=85,
    height=480,
    width=848,
    num_inference_steps=50,
    guidance_scale=4.5,
    generator=torch.Generator("cuda").manual_seed(42),
).frames[0]
export_to_video(frames, "mochi-480p.mp4", fps=30)
```
- 85 frames à 30 fps donnent environ 2,8 s ; 163 frames donnent environ 5,4 s mais coûtent beaucoup plus de VRAM au décodage.
- Le défaut historique de 19 frames donne un clip de 0,6 s : toujours fixer num_frames explicitement.
- Frames valides : suivre la contrainte 6k+1 quand l'outil l'exige (25, 31, 37, 85, 163).

## Pleine précision, chemin 42 Go et plus
- Charger sans variant, inférence sous autocast bfloat16 CUDA, comme l'exemple officiel.
- Réserver ce chemin aux H100/A100 ou multi-GPU ; découper avec device_map et max_memory si deux cartes de 24 Go.
- Qualité maximale mais téléchargement et VRAM au plus haut ; bf16 suffit pour la plupart des pubs.

## Quantification bitsandbytes
- La doc Diffusers montre un chargement quantifié, par exemple encodeur T5 en 8-bit.
- Gain mémoire réel mais qualité et vitesse variables ; tester sur un clip court avant un lot.
- Ne pas confondre quantification Diffusers et GGUF ComfyUI : ce sont deux chaînes différentes.

## Sortie et règles utilisateur
- Natif 848x480, 30 fps, sans filigrane, licence Apache-2.0.
- Pour le livrable 720p demandé : upscaler après génération, par exemple ffmpeg scale lanczos vers 1280x720, puis vérifier netteté et absence de texte déformé.
- Pour du vertical 720x1280 : générer en paysage puis recadrer intelligemment, ou générer puis padder ; ne pas étirer les visages.
- Prompt en anglais détaillé : sujet, action, caméra, lumière, style photoréaliste ; Mochi est faible en animation 2D.
- Vérifier le clip frame par frame : mains, visages, déformations sur mouvements extrêmes, limite connue du modèle.

## Pannes fréquentes
- CUDA out of memory au décodage VAE : réduire num_frames, décoder bf16, activer tiling si la version le permet.
- Overflow T5 sous autocast global : suivre la recette officielle, encodeur et VAE en float32, DiT en bf16.
- Téléchargement interrompu : reprendre avec le cache Hugging Face, ne pas relancer en double.

## Sources
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/mochi
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md
