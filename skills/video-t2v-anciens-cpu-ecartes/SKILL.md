# Anciens modèles vidéo ouverts écartés sur CPU (lot A, 13 déc. 2026)

## Use when / Not for
- Use when : on propose Zeroscope, ModelScope T2V, Hotshot-XL, LaVie,
  VideoCrafter, DynamiCrafter, SEINE ou AnimateDiff pour cette machine
  (4 cœurs partagés, 7,8 Gio RAM, 0,3–2,2 Gio libre mesuré, aucun GPU).
- Not for : Wan 2.1 1.3B GGUF sd.cpp (voie retenue, skill dédiée),
  CogVideoX en ligne (skill `cogvideox-en-ligne`, jamais local),
  modèles hébergés, machine GPU.

## Verdicts chiffrés (sources officielles/model cards, 13 déc. 2026)
- **ModelScope T2V 1.7B / Zeroscope v2 576w** : 1,7 Md params, 576×320,
  licence CC-BY-NC(-ND) non commerciale ; filigrane Shutterstock rapporté
  sur ModelScope (raison d'être du retrain Zeroscope). Doc officielle
  OpenVINO : >100 Go RAM en natif, ≥24 Go pour 432×240×16 frames.
  Impossible ici et non commercial : écarté définitivement.
- **Hotshot-XL** : 2,8 Md params sur base SDXL, GIF 1 s à 8 fps, poids fp16
  ~5,2 Go (fichiers ~7,4 Go), ~6,8 Go VRAM estimés, OpenRAIL++-M, aucune
  voie GGUF/sd.cpp officielle. Écarté CPU.
- **LaVie** : cascade 3 Md params (base + interpolation + super-résolution),
  papier officiel : 13 Go / 40 Go / 42 Go mémoire par étage, 50 steps,
  320×512×16 base. Code Apache-2.0, poids usage commercial sur demande.
  Écarté.
- **VideoCrafter2** : ~1,8 Md params, checkpoint fp32 7,4 Go, 320×512×16,
  50 steps DDIM, 12,8 Go VRAM mesurés sur RTX 4090, Apache-2.0, aucune
  quantification officielle. Écarté CPU.
- **DynamiCrafter 256 (le petit)** : tableau officiel du repo : 11,9 Go GPU
  à 256×256, 12,8 Go à 320×512, 50 steps ; variante ComfyUI bf16 ~8–10 Go
  VRAM. Écarté CPU malgré la petite résolution.
- **SEINE** : I2V dérivé LaVie/SD1.4, ~16 Go VRAM rapportés, pas de
  quantification officielle. Écarté.
- **AnimateDiff / Lightning SD1.5** : module Lightning 4-step 908–909 Mo
  (ByteDance, OpenRAIL-M) + base SD1.5 obligatoire ; le sd.cpp installé
  n'a aucune option motion-module (vérifié `--help` 13 déc. 2026) ;
  diffusers/PyTorch CPU fp32 = pic RAM > libre mesuré, ~20 s/frame sourcé.
  Non installé ; voir skill `animatediff-lightning-cpu-sd15-4steps`.
- **LTX dans sd.cpp** : seuls LTX-2.3/2.5 (22 Md) supportés, licence
  communauté ; pas de LTX-Video 2B GGUF dans sd.cpp. Écarté ici.
- **CogVideoX local** : abandonné sur instruction utilisateur 13 déc. 00:11,
  voie en ligne uniquement (Flash gratuit API BigModel, Space THUDM).

## Règle de décision réutilisable
1. Exiger le pack complet chiffré : diffusion + encodeur texte + VAE +
   activations, pas le seul fichier vitrine.
2. Mémoire officielle GPU ≥ 8 Go sans quantification GGUF officielle
   = écarté sur cette machine, sans télécharger « pour voir ».
3. Licence non commerciale ou filigrane d'entraînement = écarté pour
   les pubs, même si ça tournait.
4. Seule exception CPU prouvée du lot A : Wan 2.1 T2V 1.3B GGUF sd.cpp
   en basse résolution (skill `wan21-t2v-13b-sdcpp-cpu-gguf`).
5. Sinon : hébergé gratuit sans filigrane (Flow/Vids/Movoa/CogVideoX en
   ligne) ou motion design local ; jamais de promesse CPU inventée.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Aucun paiement, compte ou clé sans accord explicite.
- Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU.

## Critères d'acceptation
- Tout écart cite un chiffre et sa source datée, pas une impression.
- Aucun poids écarté téléchargé ; budget disque du lot respecté.
- Alternative nommée à chaque écart (hébergé ou Wan GGUF ou motion design).

## Sources
- docs.openvino.ai notebook Zeroscope ; carte cerspense/zeroscope_v2_576w.
- hotshotco/Hotshot-XL (HF + GitHub) ; Vchitect/LaVie + papier IJCV 2024.
- AILab-CVC/VideoCrafter ; Doubiiu/DynamiCrafter tableau VRAM officiel.
- ByteDance/AnimateDiff-Lightning ; leejet/stable-diffusion.cpp docs.
- Détail complet : ~/workspace/tools/video-cpu-lot-a/README.md.
