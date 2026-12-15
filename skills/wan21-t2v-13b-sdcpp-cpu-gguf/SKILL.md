# Wan 2.1 T2V 1.3B sur CPU via stable-diffusion.cpp (GGUF)

## Use when / Not for
- Use when : text-to-video local sans GPU (4 cœurs partagés, 7,8 Gio RAM,
  aucun GPU), clip court basse résolution puis upscale 720p, aucun filigrane,
  aucun compte. Licence Apache-2.0 (code + poids Wan-AI).
- Not for : Wan 14B/5B, I2V (le 1.3B T2V ne fait pas d'image-to-video),
  production rapide, visage fidèle, texte lisible dans le clip.

## Faits vérifiés (13 déc. 2026, sources officielles)
- sd.cpp (leejet, MIT) supporte Wan 2.1/2.2 en `-M vid_gen`
  (docs/models/wan.md) ; modèle vidéo supportés : Wan, LTX-2.3/2.5,
  HunyuanVideo 1.5, MiniMax-H3, LingBot — pas CogVideoX, pas AnimateDiff.
- Wan-AI : 1.3B = 480p natif, 8,19 Go VRAM annoncés, 5 s 480p ≈ 4 min sur
  RTX 4090 sans quantification. Sur CPU : beaucoup plus lent, mesurer.
- Pack complet obligatoire (pas que la diffusion) :
  - diffusion `wan2.1_t2v_1.3B_fp16.safetensors` 2 838 303 560 o
    (Comfy-Org/Wan_2.1_ComfyUI_repackaged) → convertir GGUF Q4_K localement ;
  - VAE `wan_2.1_vae.safetensors` 253 815 318 o (même repo) ;
  - encodeur `umt5-xxl-encoder-Q4_K_S.gguf` 3 497 596 768 o
    (city96/umt5-xxl-encoder-gguf, référencé par la doc sd.cpp) —
    UMT5-XXL 4,7 Md params, c'est lui le poste RAM/disque dominant.
- Aucun GGUF 1.3B officiel leejet/city96 : convertir soi-même depuis le fp16.

## Commandes
```sh
cd ~/workspace/tools/video-cpu-lot-a
SD=~/workspace/tools/sd-cpp/bin/sd-cli
# Quantifier la diffusion (une fois)
$SD -M convert --diffusion-model models/wan2.1_t2v_1.3B_fp16.safetensors \
  --type q4_K -o models/wan2.1_t2v_1.3B_q4_K.gguf
# Mini-clip CPU : basse résolution, peu de frames/steps d'abord
/usr/bin/time -v $SD -M vid_gen \
  --diffusion-model models/wan2.1_t2v_1.3B_q4_K.gguf \
  --vae models/wan_2.1_vae.safetensors \
  --t5xxl models/umt5-xxl-encoder-Q4_K_S.gguf \
  -p "a red flamboyant tree beside a calm lagoon at golden hour, gentle breeze, slow camera push-in" \
  --cfg-scale 6.0 --sampling-method euler --flow-shift 8 \
  -W 416 -H 240 --video-frames 17 --fps 8 --steps 12 \
  -t 4 --mmap --vae-tiling --temporal-tiling \
  -o tests/mini-clip.mp4
```
- Dimensions multiples de 16 ; frames en 4n+1 (9, 13, 17, 21…) à cause du
  VAE temporel ×4. CFG ~6 et flow-shift 8 = réglages officiels 1.3B.
- RAM tendue : `--mmap`, `--params-backend disk` si disponible dans le build,
  `--max-ram <Gio>`, un seul test lourd à la fois, `free -h` avant lancement.
- Ne jamais lancer deux générations lourdes en parallèle sur cette machine.

## Échelle de test honnête
1. 256×144, 9 frames, 8 steps : preuve de fonctionnement + temps/step mesuré.
2. Extrapoler linéairement (pixels × frames × steps) avant tout clip 480p.
3. Clip utile : 416×240 ou 480×272, 33–49 frames, 20–30 steps seulement si
   le temps extrapolé tient dans le délai ; sinon hébergé.
4. Upscale tuilé (Real-ESRGAN local) vers 720p, RIFE si fps bas, texte et
   prix ajoutés au montage, jamais demandés au modèle.
5. Annoncer « généré basse résolution, upscalé 720p », jamais « natif 720p ».

## Qualité et limites
- Mouvement simple, une action, caméra lente ; foule/mains/texte = échecs.
- Prompt anglais ou chinois détaillé ; négatif officiel Wan si artefacts.
- Consentement réel pour toute personne réelle ; aucun filigrane local.
- Journal : seed, prompt, steps, résolution, frames, temps, RAM pic
  (`/usr/bin/time -v` Maximum resident set size), verdict frames extraites.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Aucun paiement, compte ou clé sans accord explicite ; quotas honnêtes.
- Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU, RAM libre 0,3–2,2 Go.

## Critères d'acceptation
- Frames extraites et inspectées (début/milieu/fin, coins filigrane).
- Durée, résolution, fps, poids mesurés par ffprobe avant annonce.
- Temps de calcul et RAM pic mesurés, pas estimés, pour le clip preuve.
- Limite réelle dite : natif ou upscalé, steps réduits ou pleins.

## Sources
- github.com/leejet/stable-diffusion.cpp docs/models/wan.md (lu 13 déc. 2026).
- Carte Wan-AI/Wan2.1-T2V-1.3B-Diffusers : Apache-2.0, 8,19 Go VRAM, 480p.
- Tailles fichiers : API Hugging Face Comfy-Org et city96, 13 déc. 2026.
- Installation locale : ~/workspace/tools/video-cpu-lot-a/README.md + tests/.

## Mesures réelles lot A (13 déc. 2026, cette machine partagée)
- 320x192, 17 frames, 8 fps, 12 steps, CFG 6 : 1 221,7 s total
  (encode UMT5 78,7 s + sampling 629,8 s + VAE tuilé 509,3 s),
  RSS pic 3,14 Gio, clip 85 673 o, qualité abstraite (sous-résolution/steps).
- Extrapolation 832x480/49f/30 steps : 7-11 h. Décor d'urgence seulement ;
  production hébergée. Détail : ~/workspace/tools/video-cpu-lot-a/README.md.
