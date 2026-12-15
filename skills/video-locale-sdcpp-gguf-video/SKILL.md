# stable-diffusion.cpp vidéo GGUF : Wan, LTX, AnimateDiff

## État vérifié le 12 déc. 2026
- sd.cpp (leejet, MIT, ggml) supporte en vidéo : Wan2.1/Wan2.2 (sept. 2025),
  Wan2.1 VACE, LTX-2.3/LTX-2.5, HunyuanVideo 1.5, MiniMax-H3 ; backends CPU
  (AVX/AVX2/AVX-512), CUDA, Vulkan, Metal ; poids safetensors et GGUF.
- AnimateDiff SD1.5 (modules v2/v3, --motion-module) ajouté par PR #1784 (juil. 2026) :
  module v3 ≈ 836 Mo, résolution native 512×512, 16 frames de référence.
- Binaire installé ici : commit 066b4a5, mode vid_gen présent, mais --motion-module
  absent de son --help vérifié : ne pas supposer AnimateDiff sd.cpp sans mise à jour.
- SVD et Mochi ne figurent pas dans les modèles vidéo supportés par sd.cpp :
  la quantification GGUF ne les rend donc pas accessibles par cette voie.

## Budgets de poids réels (le piège de l'encodeur texte)
| Modèle | Diffusion GGUF | Encodeur texte | VAE | Pack complet |
|---|---|---|---|---|
| Wan2.1 T2V 1.3B Q4 | 0,816 Go | UMT5-XXL Q4_K_M 3,66 Go | 0,254 Go | 4,73 Go |
| Wan2.1 T2V 1.3B, encodeur Q2_K | 0,816 Go | 1,86 Go | 0,254 Go | 2,93 Go |
| Mochi 1 GGUF Q3_K_M (ComfyUI, pas sd.cpp) | 4,31 Go | T5-XXL Q4_0 2,90 Go | FP8 0,46 Go | 7,67 Go |
| AnimateDiff v3 + SD1.5 | checkpoint ~2–4 Go | CLIP inclus | inclus | module 0,836 Go en plus |
- Règle : quantifier la diffusion ne suffit pas ; l'encodeur (UMT5/T5-XXL) domine.
- La table d'embeddings UMT5 déquantifiée fp32 ≈ 4,2 Go de RAM si le runtime la
  matérialise : vérifier le comportement mmap du build avant tout essai basse RAM.

## Commande de référence (machine GPU ou test micro accordé)
    sd-cli -M vid_gen --diffusion-model wan2.1_t2v_1.3B-Q4_K_S.gguf       --t5xxl umt5-xxl-encoder-Q4_K_M.gguf --vae wan_2.1_vae.safetensors       --cfg-scale 6.0 --sampling-method euler --flow-shift 3.0       -W 832 -H 480 --video-frames 33 --mmap --vae-tiling -t 4 -v
- Test micro CPU éventuel : -W 416 -H 240 --video-frames 17, steps réduits,
  charge machine faible, RAM libre mesurée avant, arrêt si swap/OOM.
- Ne jamais lancer un tel test pendant un chantier client en cours sur la VM partagée.

## Temps de référence et honnêteté
- GPU RTX PRO 6000, Wan1.3B Q4 optimisé : 104 s pour 65 frames 832×480, 20 steps
  (benchmark publié, un seul run) ; officiel Wan : 5 s 480p en ~4 min sur RTX 4090.
- Aucun temps CPU sd.cpp vidéo publié trouvé le 12 déc. 2026 : toute estimation
  CPU (heures par clip) doit être étiquetée estimation, jamais présentée comme mesure.
- Ancre locale image : DreamShaper 8 LCM 512×512, 6 steps = 495 s sous charge ;
  une vidéo multiplie frames × steps, d'où l'ordre de grandeur défavorable.

## Quand cette voie devient la bonne
- PC avec GPU ≥8 Go VRAM : Wan1.3B GGUF sd.cpp ou ComfyUI, clips 480p puis upscale 720p.
- Expérimentation CPU assumée : AnimateDiff-Lightning via diffusers reste mieux
  documenté en temps CPU que Wan sd.cpp ; comparer avant de télécharger des Go.
- Toujours vérifier : licence du checkpoint de base (SD1.5 OpenRAIL-M, Wan Apache-2.0),
  sha256 des poids, et absence de filigrane dans la sortie (aucun en local).

## Sources (lues le 12 déc. 2026)
- README et docs Wan : https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/wan.md
- PR AnimateDiff sd.cpp : https://github.com/leejet/stable-diffusion.cpp/pull/1784
- Benchmarks Wan GGUF : https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF/blob/main/BENCHMARKS.md
- Tailles de packs Wan : https://saient.co.uk/how-wan-2-1-runs-on-a-phone

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
