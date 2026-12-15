# HunyuanVideo-1.5 + CogVideoX — vérification 12 déc. 2026

Sources officielles uniquement : GitHub Tencent-Hunyuan/HunyuanVideo-1.5,
model card HF tencent/HunyuanVideo-1.5, GitHub zai-org/CogVideo
(ex-THUDM), model cards HF zai-org/CogVideoX-2b/-5b/-5b-I2V,
MODEL_LICENSE zai-org/CogVideo. Lus le 12 déc. 2026.
Machine : 4 cœurs partagés, 7,8 Go RAM (0,63-0,82 Go dispo mesurés),
aucun GPU, 116 Go disque libres. Aucun poids téléchargé.

## HunyuanVideo-1.5 (Tencent, 20 nov. 2025)
- DiT 8,3B + VAE 3D causal ; T2V + I2V ; 480p/720p natifs, SR séparée
  vers 1080p ; 121 frames défaut (≈5 s), 50 steps ; aucun audio.
- Licence Tencent Hunyuan Community (HF : license other,
  tencent-hunyuan-community, extra_gated_eu_disallowed) : ne s'applique
  pas UE/UK/Corée du Sud, licence séparée >100M MAU, pas d'amélioration
  d'un autre modèle avec les sorties. Ni MIT ni Apache-2.0.
- Officiel : GPU NVIDIA CUDA, min 14 Go VRAM avec offloading, Linux,
  Python ≥3.10 ; RAM système non chiffrée (offload → ≥32 Go pratique).
- Poids pack 720p ≈29-30 Go : transformer ≈16,6 Go bf16/fp16
  (FP8 distillé ≈8,3), Qwen2.5-VL-7B ≈9,4 FP8/16,6 bf16, ByT5 0,44,
  VAE 2,5, vision I2V 0,86. Pack FP8 minimal ≈20,6 Go > RAM totale.
- Temps officiel par clip : non publié au README (cache ~2×, CFG-distill
  ~2×, sparse 1,5-2× annoncés) ; ne pas promettre de durée bureau.
- Verdict ici : impossible CPU. PC : 16 Go VRAM limite basse offload,
  24 Go confortable 720p, RAM 32 Go, NVMe.

## CogVideoX (THUDM/Zhipu, org actuelle zai-org)
- 2B (6 août 2024) T2V, 5B (27 août 2024) T2V, 5B-I2V (19 sept. 2024) :
  720×480 imposé, 49 frames, 6 s, 8 fps, prompt EN ≤226 tokens, sans audio.
- 1.5-5B/-I2V (8 nov. 2024) : 1360×768 (I2V flexible 768-1360),
  16N+1 frames défaut 81, 16 fps, 5/10 s, prompt EN ≤224 tokens.
- Licences différentes : code Apache-2.0 ; 2B Apache-2.0 (commercial
  libre) ; 5B T2V+I2V CogVideoX LICENSE (académique libre, commercial =
  enregistrement gratuit, ≤1M visites/mois, droit chinois/Haidian).
- VRAM officielle diffusers optimisations complètes, testé A100/H100 :
  2B FP16 dès 4 Go / INT8 3,6 ; 5B BF16 dès 5 / INT8 4,4 ;
  1.5-5B BF16 dès 10 / INT8 7. SAT : 18 / 26 / 76 Go. Sans optimisations
  pic ≈×3. FP8 = H100+, pas de INT4, Python 3.10-3.12.
- Poids : 2B ≈13,8 Go (transformer 3,4 + T5-XXL 9,5 + VAE 0,86) ;
  5B/1.5 ≈21-22 Go (transformer ≈11,1 + T5-XXL 9,5 + VAE 0,86).
  L'offload déplace ces poids en RAM système (≥32 Go pratique).
- Temps officiel 50 steps : 2B ~90 s A100/~45 s H100 ; 5B ~180/~90 s ;
  1.5-5B 5 s ~1000 s A100/~550 s H100 ; INT8 5B Colab T4 ~30 min.
- Verdict ici : impossible CPU (T5-XXL seul 9,5 Go > RAM totale,
  aucun mode CPU/GGUF officiel). PC : 8-12 Go VRAM 2B/5B offload,
  12-16 Go 1.5-5B lent, RAM 32 Go.

## Corrections comparatifs
- « HunyuanVideo-1.5 Apache-2.0 / libre commercial partout » : faux,
  licence Tencent territoriale (model card officielle).
- « CogVideoX Apache-2.0 » sans variante : faux pour 5B/5B-I2V.
- « 3,6-5 Go VRAM = petit GPU/CPU facile » : planchers VRAM avec offload
  massif vers RAM, testés A100/H100 ; RAM et temps restent élevés.
- « GPU relativement modestes » (README : GTX 1080 Ti 2B, RTX 3060 5B) :
  vrai en VRAM diffusers, mais 480p/8 fps et encodeur 9,5 Go en RAM.
- « 720p CogVideoX » : seulement 1.5-5B (1360×768) ; 2B/5B = 720×480.
