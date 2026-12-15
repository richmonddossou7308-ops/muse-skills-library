# HunyuanVideo-1.5 en local : installation GPU honnête

HunyuanVideo-1.5 (Tencent, 20 nov. 2025) : DiT 8,3B + VAE 3D causal, T2V et I2V, 480p/720p natifs, super-résolution séparée vers 1080p, aucun audio généré.

## Chiffres et verdict vérifiés
- Minimum officiel : GPU NVIDIA CUDA, 14 Go VRAM avec model offloading, Linux, Python ≥3.10. Aucun mode CPU officiel.
- Poids : transformer 8,3B ≈16,6 Go en bf16/fp16 (≈8,3 Go en FP8 distillé), encodeur Qwen2.5-VL-7B ≈9,4 Go FP8 / 16,6 Go bf16, ByT5 ≈0,44 Go, VAE ≈2,5 Go, vision I2V ≈0,86 Go ; pack 720p ≈29-30 Go disque, dépôt officiel complet beaucoup plus gros (toutes variantes) : ne télécharger qu'une variante.
- RAM système : non chiffrée par Tencent ; l'offloading déplace les poids en RAM, prévoir ≥32 Go pour 14-16 Go VRAM, 24 Go VRAM confortable.
- Ici (CPU, ~0,6-2 Go RAM libres) : impossible, poids du seul encodeur texte > RAM libre ×4. Ne rien télécharger.

## Déroulé pas à pas (PC GPU uniquement)
1. git clone https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5.git && cd HunyuanVideo-1.5
2. python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt  # torch CUDA adapté à la carte
3. Télécharger UNE variante (ex. transformer/720p_i2v) + vae + text_encoder depuis tencent/HunyuanVideo-1.5 selon checkpoints-download.md.
4. torchrun --nproc_per_node=1 generate.py --prompt "..." --image_path ./image.png --resolution 720p --aspect_ratio 9:16 --seed 1 --cfg_distilled true --rewrite false --output_path ./outputs/clip.mp4 --model_path ckpts
5. OOM VRAM >14 Go : export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True,max_split_size_mb:128 ; OOM RAM : --overlap_group_offloading false.

## Pièges
- Confondre plancher VRAM avec offload et mémoire totale : la RAM système porte les poids.
- Télécharger tout le dépôt au lieu d'une variante : dizaines de Go inutiles.
- Promettre le temps A100/H100 du tableau officiel sur une carte bureau.
- Oublier l'encodeur texte dans le calcul : il dépasse souvent le transformer quantifié.
- Livrer du 480p upscalé en le présentant comme 720p natif.
- Ignorer la licence de la variante exacte avant une pub client.

## Critères d'acceptation
- Clip vérifié sur frames début/milieu/fin, durée/résolution/fps mesurés au ffprobe.
- Temps réel et VRAM pic du premier clip notés, pas estimés.
- Licence de la variante relue et archivée avant usage commercial.
- Aucun filigrane, voix entière synchronisée au montage, fichier lisible sur téléphone.
- Journal : modèle/variante, prompt exact, seed, steps, CFG, machine, verdict retenu/rejeté.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,6-2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût matériel est le vrai prix.

## Sources officielles (lues le 12 déc. 2026)
- GitHub Tencent-Hunyuan/HunyuanVideo-1.5 et model card Hugging Face tencent/HunyuanVideo-1.5 (licence : tencent-hunyuan-community, extra_gated_eu_disallowed).
- README officiel : sortie 20 nov. 2025, 8,3B, GPU NVIDIA CUDA, minimum 14 Go VRAM avec offloading, Linux, Python ≥3.10, résolution 480p/720p, 121 frames par défaut, 50 steps.
- Ne pas utiliser les comparatifs/blogs pour les chiffres : relire README + LICENSE du checkpoint exact le jour du téléchargement.

## Exemple d'application
- Brief : pub verticale 720×1280, clip de 5 s enchaîné, voix Bella entière ajoutée au montage.
- Décision écrite avant génération : variante exacte, licence relue, territoire de diffusion, machine visée.
- Si la machine est la VM CPU de référence, arrêter ici et basculer en hébergé gratuit sans filigrane.
- Sur PC GPU, générer un seul clip test, chronométrer, mesurer VRAM pic et RAM système.
- Comparer frames début, milieu et fin au brief : sujet entier, identité, mains, fond stable.
- Rejeter tout clip avec texte déformé, visage instable ou mouvement contraire au prompt.
- Exporter en H.264, vérifier durée et résolution au ffprobe, tester la lecture sur téléphone.
- Archiver prompt, seed, steps, CFG, variante et temps réel dans le journal de production.
- Ne promettre un délai de série qu'après ce clip test mesuré sur la carte réelle.
- Signaler toute réserve : résolution native inférieure, offload lent, licence conditionnelle.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Modèle et variante exacts, source officielle du téléchargement, date de lecture de la licence.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
