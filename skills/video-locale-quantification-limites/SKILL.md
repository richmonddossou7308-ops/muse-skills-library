# Quantification vidéo GGUF/FP8 : limites honnêtes

## Ce que la quantification réduit vraiment
- Le stockage et la mémoire des poids : Q4 ≈ 0,5 octet/paramètre, Q8/FP8 ≈ 1,
  bf16 = 2, fp32 = 4, plus les échelles de quantification.
- Exemples mesurés : Wan2.1 1.3B diffusion Q4 = 0,816 Go contre 2,84 Go en F16 ;
  Mochi DiT Q3_K_M = 4,31 Go contre 10,03 Go en FP8 scalé Comfy-Org.
- Parfois le temps GPU, modestement : Wan1.3B Q4 optimisé 104 s contre 125 s FP16
  sur RTX PRO 6000 (un run publié, 65 frames 832×480, 20 steps).

## Ce qu'elle ne réduit pas
- L'encodeur texte : UMT5-XXL Q4_K_M = 3,66 Go, soit 4,5× la diffusion Wan1.3B Q4 ;
  T5-XXL Q4_0 Mochi = 2,90 Go. Le pack complet reste de 2,93 Go (Wan, encodeur Q2)
  à 7,67 Go (Mochi Q3) — au-dessus de la RAM libre de la VM de référence.
- Les activations : frames × résolution × latents, inchangées par la quantification
  des poids ; le décodage VAE long reste le pic mémoire (Mochi 163 f. ~70 Go fp32).
- Le nombre de passages : steps × CFG ; seule la distillation (Lightning, LCM,
  Turbo, modèles distilled) réduit ce facteur, pas le format des poids.
- La déquantification CPU : sur CPU sans instructions adaptées, Q4 peut être plus
  lent par paramètre utile que bf16 sur GPU ; aucun gain CPU vidéo publié pour SVD/Mochi.

## Formats et runtimes à ne pas confondre
- GGUF (ggml) : sd.cpp et ComfyUI-GGUF ; sd.cpp vidéo = Wan/LTX/Hunyuan/AnimateDiff,
  pas SVD ni Mochi. Un fichier GGUF Mochi exige ComfyUI et donc un GPU en pratique.
- FP8 scalé (ComfyUI natif) : Mochi FP8 <20 Go VRAM ; exige un GPU FP8 récent pour
  le gain de vitesse, sinon simple gain mémoire.
- INT8 torchao / offload diffusers : CogVideoX-2B dès ~3,6 Go VRAM documentés,
  au prix d'offload massif vers la RAM système et de temps allongés.
- ONNX : excellent pour petits modèles (rembg, Real-ESRGAN, FOMM 228 Mo installables
  CPU) ; aucun export ONNX officiel SVD/Mochi utilisable sur 8 Go RAM n'est connu.

## Règle de décision
1. Calculer le pack complet (diffusion + encodeur + VAE), jamais la diffusion seule.
2. Ajouter activations et marge ×1,5 ; comparer à la RAM/VRAM libre mesurée.
3. Vérifier que le runtime visé supporte le modèle quantifié (sd.cpp ≠ ComfyUI).
4. Exiger un temps publié au palier visé ; sinon étiqueter « non prouvé ».
5. Si le pack dépasse la machine, changer de modèle (plus petit/distillé) plutôt
   que de quantifier plus fort : Q2 dégrade l'encodeur et le suivi de prompt.

## Application à la VM de référence (4 cœurs, ~0,8–2 Go RAM libres)
- Mochi Q3 pack 7,67 Go : exclu. SVD fp16 ~4,5 Go + activations : exclu.
- Wan1.3B pack minimal 2,93 Go : expérimental seulement, RAM libérée, micro-format,
  accord préalable pour le téléchargement ; aucun temps CPU promis.
- Voies quantifiées réellement adaptées : image sd.cpp Q4 (installée, 495 s/512×512),
  FOMM/RIFE/rembg ONNX — animation et finition, pas génération vidéo de diffusion.

## Sources (lues le 12 déc. 2026)
- Tailles packs Wan : https://saient.co.uk/how-wan-2-1-runs-on-a-phone
- Packs Mochi mesurés : https://modelfit.io/video/mochi-1/
- Benchmark Wan GGUF : https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF/blob/main/BENCHMARKS.md
- sd.cpp modèles supportés : https://github.com/leejet/stable-diffusion.cpp

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
