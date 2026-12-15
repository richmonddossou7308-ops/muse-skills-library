# Image IA locale CPU — sd.cpp + DreamShaper 8 LCM (12 déc. 2026)

Installé suite au guide FLAMME, adapté à cette machine : Linux x86_64,
4 cœurs partagés (AMD EPYC, AVX-512, backend ggml zen4), 7,8 Gio RAM
(0,2-1,3 Gio disponible pendant l'installation, autres chats actifs),
aucun GPU. **Total disque : 3,89 Go** (budget 8 Go respecté).
Aucun compte, aucune clé, aucun paiement, aucun filigrane.

## Installé + testé

- **stable-diffusion.cpp** (leejet), release officielle GitHub
  `master-1234-066b4a5` (12 déc. 2026), binaire
  `sd-master-066b4a5-bin-Linux-Ubuntu-24.04-x86_64.zip` (35 328 331 octets),
  sha256 vérifié contre le digest publié par GitHub :
  `388a5318ecee7211d7ef0c51030d021d6c83f3b20629bd18470b059c15d90cc4`.
  Licence **MIT** (texte dans `bin/stable-diffusion.cpp.txt`).
  Exécutables : `bin/sd-cli`, `bin/sd-server` (Web UI locale intégrée).
- **DreamShaper 8 LCM** de Lykon (auteur), fichier officiel Hugging Face
  `Lykon/dreamshaper-8-lcm` / `DreamShaper8_LCM.safetensors`
  (2 133 804 992 octets), sha256 LFS vérifié :
  `a4f3e1526c5dc4fcbe342f5c410d83ae202c7a415fcefcbb92e0f93fcd0a87c3`.
  Licence **CreativeML OpenRAIL-M** (restrictions d'usage Attachment A ;
  termes Civitai de Lykon rapportés par les redistributions : pas de
  vente du modèle/merges). Variante LCM du DreamShaper 8 (SD 1.5) :
  prévue pour ~4-8 steps au lieu de ~20, donc adaptée au CPU ; qualité
  max inférieure au DreamShaper 8 plein selon l'auteur. Le DreamShaper 8
  non-LCM de l'auteur n'est publié qu'en composants diffusers séparés.
- **GGUF Q4_0 quantifié localement** : `models/DreamShaper8_LCM-q4_0.gguf`
  (1 625 571 520 octets, sha256
  `cc821b8410a263618ba8fa7597ff8f685370c9bd7988b1d899763d77db80ff6b`),
  conversion streaming 23,2 s, RSS max 504 Mo.

## Test réel (12 déc. 2026)

512×512, 6 steps LCM, CFG 1,5, seed 42, 4 threads, `--mmap --vae-tiling` :
**495,3 s au total (8 min 15)** — sampling 314,4 s (~51 s/step) +
décodage VAE tuilé 178,8 s ; **RSS max 1 641 Mo**, aucun OOM malgré
~1,3 Gio RAM disponible au départ. Image PNG 512×512 RGB, 508 779 octets :
`tests/test-dreamshaper8-lcm-q4-512.png` (vérifiée visuellement : arbre
rouge au bord d'une lagune au coucher du soleil, reflet dans l'eau ;
log complet `tests/generation.log`).

Lecture honnête : faisable mais lent sous charge partagée. Leviers non
testés ici : 4 steps (recommandé 4-8), sans `--vae-tiling` (plus rapide
mais pic RAM VAE plus haut), machine moins chargée. 512×768 ou 20 steps
non-LCM = proportionnellement plus long (~×1,5 et ~×3,3 sampling).

## Différés (chiffrés)

- **Z-Image Turbo** (Apache-2.0) : diffusion GGUF Q2_K 2,59 Go (leejet) /
  Q4_K 3,86 Go + encodeur texte Qwen3-4B ~2,5 Go (Q4_K_M) + VAE ~0,34 Go
  = ≥ 5,4 Go disque, modèle 6B + encodeur 4B en RAM, très au-delà du
  ~1 Gio disponible ici ; le README Open Generative AI recommande 16 Go
  RAM et signale des blocages sur 8 Go. Différé jusqu'à RAM libre stable
  ≥ 8-12 Gio.
- **Open Generative AI** v2.1.0 (MIT) : AppImage Linux 186 678 367 octets
  (sha256 GitHub `f95e356e…`), GUI Electron — pas d'écran ici,
  FUSE/AppArmor fragiles en VM headless, et elle ne fait que piloter le
  même sd.cpp en local. Non installée ; `sd-cli` (scriptable) et
  `sd-server` (Web UI locale) couvrent le besoin sans compte.

## Commandes exactes

```sh
cd ~/workspace/tools/sd-cpp

# (Re)quantifier depuis le safetensors auteur
./bin/sd-cli -M convert -m models/DreamShaper8_LCM.safetensors \
  -o models/DreamShaper8_LCM-q4_0.gguf --type q4_0

# Générer (réglages LCM recommandés : sampler lcm, 4-8 steps, CFG 1-2, 512 natif)
./bin/sd-cli -m models/DreamShaper8_LCM-q4_0.gguf \
  -p "a red flamboyant tree in bloom beside a calm lagoon at golden hour, Benin, detailed, photorealistic" \
  -n "blurry, deformed, watermark, text" \
  -W 512 -H 512 --steps 6 --cfg-scale 1.5 --sampling-method lcm \
  --seed 42 -t 4 --mmap --vae-tiling \
  -o tests/test-dreamshaper8-lcm-q4-512.png

# Web UI locale (optionnel, même moteur)
./bin/sd-server --model-dir models
```

Prompt en anglais recommandé (CLIP SD 1.5). Ne pas lancer en parallèle
d'un autre gros chantier : RSS ~1,6 Go, ~8 min/image 512² sous charge.
