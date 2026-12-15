# Alternatives vidéo CPU — lot A (13 déc. 2026)

Machine : 4 cœurs partagés, 7,8 Gio RAM (0,3–2,2 Gio disponible mesuré pendant
le lot, autres lots parallèles), aucun GPU, ~115 Go disque libre.
Règles : 720p cible finale via upscale, aucun filigrane, consentement personnes
réelles, budget lot ≤ 12 Go, sources officielles, aucun compte/paiement/clé.

## Retenu et installé : Wan 2.1 T2V 1.3B via stable-diffusion.cpp (déjà installé)

- sd.cpp (leejet, MIT) supporte officiellement Wan 2.1/2.2 en mode `vid_gen`
  (docs/models/wan.md) ; LTX-2.3/2.5 et HunyuanVideo 1.5 aussi, **pas CogVideoX**
  (absent de la liste des modèles vidéo supportés).
- Wan2.1-T2V-1.3B : Apache-2.0 (code + poids), 480p natif, 8,19 Go VRAM annoncés
  par Wan-AI pour 5 s 480p sur GPU grand public (~4 min sur RTX 4090 sans
  quantification) — ici voie CPU quantifiée GGUF + mmap, basse résolution.
- Fichiers (sources officielles/Comfy-Org repackaged, quantif. locale sd.cpp) :
  - `wan2.1_t2v_1.3B_fp16.safetensors` 2 838 303 560 o (Comfy-Org/Wan_2.1_ComfyUI_repackaged)
  - `wan_2.1_vae.safetensors` 253 815 318 o (idem)
  - `umt5-xxl-encoder-Q4_K_S.gguf` 3 497 596 768 o (city96/umt5-xxl-encoder-gguf,
    encodeur référencé par la doc sd.cpp ; UMT5-XXL = le gros morceau, 4,7 Md params)
  - Conversion locale diffusion → GGUF Q4_K (voir tests/) ; le fp16 source est
    supprimé après conversion réussie pour tenir le budget (re-téléchargeable).
- Test réel : voir `tests/` (mini-clip, durée/RAM pic mesurées, log complet).

## Écartés avec preuves chiffrées (sources officielles/model cards)

- **LTX GGUF (sd.cpp)** : sd.cpp ne supporte que LTX-2.3/2.5 (22 Md params,
  licence communauté) — aucun LTX-Video 2B dans sd.cpp ; LTX-2.x quantifié reste
  ≫ RAM ici. Écarté.
- **CogVideoX local/GGUF** : abandonné sur instruction utilisateur 13 déc. 00:11
  (« installer en ligne ») ; aucun poids téléchargé. Voir section en ligne
  ci-dessous + skill `cogvideox-en-ligne`.
- **AnimateDiff / AnimateDiff-Lightning SD1.5** : module Lightning 4-step
  908–909 Mo (ByteDance, CreativeML OpenRAIL-M, base SD1.5 requise en plus),
  mais sd.cpp installé n'a **aucune option motion-module** (vérifié `--help`) ;
  voie diffusers/PyTorch CPU fp32 : base ~4 Go RAM + module + activations
  16 frames = pic > RAM disponible mesurée (0,3–2,2 Gio) et ~20 s/frame sourcé
  ailleurs. Non installé dans ce lot (skill existante
  `animatediff-lightning-cpu-sd15-4steps`).
- **ModelScope T2V 1.7B / Zeroscope v2 576w** : 1,7 Md params, licence
  CC-BY-NC(-ND) non commerciale, filigrane Shutterstock rapporté sur ModelScope ;
  doc officielle OpenVINO : >100 Go RAM en 576×320 natif, ≥24 Go pour
  432×240×16 frames. Impossible ici + non commercial. Écarté.
- **Hotshot-XL** : 2,8 Md params sur base SDXL, poids fp16 ~5,2–7,4 Go,
  ~6,8 Go VRAM estimés, GIF 1 s 8 fps, OpenRAIL++-M, pas de voie GGUF/sd.cpp.
  Écarté CPU.
- **LaVie** : 3 Md params cascade (base+interpolation+VSR), papier officiel :
  13 Go / 40 Go / 42 Go mémoire par étage, 50 steps. Écarté.
- **VideoCrafter2** : ~1,8 Md params, checkpoint fp32 7,4 Go, 12,8 Go VRAM
  mesurés 320×512 (4090), 50 steps DDIM, Apache-2.0 mais aucune quantification
  officielle. Écarté CPU.
- **DynamiCrafter (petit 256)** : tableau officiel repo : 11,9 Go GPU à
  256×256, 50 steps ; variante ComfyUI bf16 ~8–10 Go VRAM. Écarté CPU.
- **SEINE** : I2V basé LaVie/SD1.4, ~16 Go VRAM rapportés, pas de quantification
  officielle. Écarté.

## CogVideoX EN LIGNE (précision utilisateur 13 déc. 00:11 — aucun local)

Vérifié 13 déc. 2026, aucun compte créé, aucun paiement :

1. **API officielle Zhipu BigModel (docs.bigmodel.cn, page prix officielle)** :
   `CogVideoX-Flash` **gratuit**, `CogVideoX-2` 0,5 ¥/vidéo (batch 0,25 ¥),
   `CogVideoX-3` 1 ¥/vidéo. CogVideoX-3 : 5/10 s, jusqu'à 4K, 30/60 fps,
   première+dernière frame, audio optionnel ; tailles dont **720×1280** et
   1280×720 (doc Z.ai internationale : 0,20 $/vidéo, endpoint
   `api.z.ai/api/paas/v4/videos/generations`, prompt ≤512 car., image ≤5 Mo).
   Compte + clé API indispensables (plateforme chinoise, facturation ¥ ;
   Z.ai = voie internationale). Filigrane : non annoncé sur l'API — à vérifier
   au premier export réel avant tout livrable.
2. **HF Space officiel THUDM/CogVideoX-5B-Space** : démo académique gratuite
   T2V/I2V/V2V, prompt anglais, file GPU partagée (quota ZeroGPU selon compte),
   super-résolution 720×480→1440×960 et interpolation 8→16 fps intégrées.
   Modèle 5B : 720×480, 49 frames, 6 s, 8 fps natif. Usage recherche —
   licence 5B = enregistrement commercial gratuit + ≤1M visites/mois.
   Meilleure route **gratuite sans compte ni filigrane visible rapporté**
   pour tester ; pas une garantie de production (file, quota).
3. **ModelScope studio ZhipuAI/CogVideoX-5b-demo** : démo alternative si file HF.
4. **Qingying (chatglm.cn/video)** : produit grand public Zhipu, gratuit
   filigrané rapporté → test seulement, jamais livrable (règle utilisateur).
5. **fal.ai `fal-ai/cogvideox-5b`** : 0,20 $/clip historiquement, mais endpoint
   rapporté **retiré le 7 nov. 2026** (404) — ne pas compter dessus.
6. **Replicate `thudm/cogvideox-t2v` / `-i2v`** : ~0,34 $ / ~0,48 $ par run
   (L40S, audit août 2026), compte + paiement requis.
7. **SiliconFlow** : crédits gratuits d'inscription rapportés (1 $ / 14 ¥ selon
   région), CogVideoX non confirmé au catalogue vidéo actuel (Wan y figure) —
   vérifier le catalogue avant de promettre.

**Meilleure route gratuite sans filigrane, clip 5 s I2V 720p** :
- Sans compte : HF Space THUDM (I2V 720×480 6 s → upscale local 720p + RIFE).
- Avec compte gratuit créé par l'utilisateur : API BigModel `CogVideoX-Flash`
  (gratuit officiel, limites de concurrence) — étapes utilisateur : créer le
  compte sur bigmodel.cn (ou z.ai pour l'international), vérifier identité si
  demandée, créer une clé API dans la console, la transmettre via le coffre
  sécurisé (jamais en clair dans le chat), puis Muse appelle l'API.
  Pour du 720×1280 natif 5 s garanti : `cogvideox-3` à 1 ¥/0,20 $ — paiement,
  accord explicite requis.
- Paramètres optimaux : prompt anglais détaillé (sujet, action unique, caméra,
  lumière, style ; ≤226 tokens modèle 5B, ≤512 car. API -3), image de départ
  nette au ratio cible, durée 5 s, fps 30 (API) ; en local après export :
  RIFE si 8 fps, upscale tuilé, motion design/texte par-dessus, voix off séparée.

Skill réutilisable : `cogvideox-en-ligne` (enrichie ce lot).

## Test réel mesuré (13 déc. 2026, ~01:22 WAT)

- Conversion diffusion fp16 → GGUF Q4_K : 288,6 s, RSS pic 419 172 Ko,
  fichier 779 Mo (sha256 8c10742c…c13e8). Source fp16 supprimée après
  conversion (sha256 be531024…24dc5, re-téléchargeable Comfy-Org).
- Mini-clip `tests/mini-clip-wan21-320x192-17f.mp4` : 320×192, 17 frames,
  8 fps, 2,125 s, 85 673 o, h264, aucun filigrane. Réglages : 12 steps euler,
  CFG 6, flow-shift 8, seed 42, 4 threads, --mmap --vae-tiling
  --temporal-tiling. RAM disponible au départ : 1,2 Gio.
- **Temps total mesuré : 1 221,7 s (20 min 22)** = encode prompt UMT5
  43,7 + 35,0 s (positif+négatif) + sampling 629,8 s (~52 s/step) +
  décodage VAE tuilé 509,3 s (2 tuiles ~254 s). **RSS pic : 3 296 280 Ko
  (3,14 Gio)**, swap entamé pendant le VAE, aucun OOM.
- Qualité (frames 0/8/16 extraites, `tests/frames-0-8-16.png`) : cohérence
  temporelle réelle mais image abstraite rouge/vert, couture de tuilage
  visible — 320×192 est très sous le 480p natif et 12 steps très sous les
  ~50 recommandés. Preuve mécanique, pas un clip livrable.
- Extrapolation honnête : 832×480, 49 frames, 30 steps ≈ ×40–60 le sampling
  mesuré, soit **7–11 h** sur cette machine partagée ; même 416×240,
  33 frames, 20 steps ≈ 1 h+. Verdict : Wan CPU = décor d'urgence/test
  hors délai, la production reste hébergée (Flow/Vids/LoreMotion/Movoa/
  CogVideoX en ligne). Piste d'optimisation non testée : sans
  --temporal-tiling / tuiles VAE plus grandes si RAM libre ≥ 3 Gio
  (le décodage = 42 % du temps), CFG réduit ou steps 8 pour brouillons.
- Disque final du lot : **4,3 Go** (budget 12 Go respecté) :
  umt5 Q4_K_S 3,3 Go + diffusion Q4_K 779 Mo + VAE 243 Mo + tests.
- Skills : `wan21-t2v-13b-sdcpp-cpu-gguf` et `video-t2v-anciens-cpu-ecartes`
  (admit-skill ADMIS, score max 39/45), `cogvideox-en-ligne` enrichie
  (Flash gratuit officiel, fal retiré, Replicate payant).
