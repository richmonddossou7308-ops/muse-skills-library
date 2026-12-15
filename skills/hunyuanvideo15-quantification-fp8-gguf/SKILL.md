# HunyuanVideo-1.5 : FP8, distillé, GGUF — limites

Quantifier réduit les poids du transformer, pas l'encodeur Qwen2.5-VL-7B ni les activations 121 frames.

## Chiffres et verdict vérifiés
- Transformer fp16/bf16 ≈16,6 Go ; FP8 distillé ≈8,3 Go ; encodeur texte FP8 ≈9,4 Go reste le plus gros bloc après le transformer FP8.
- Variantes officielles : CFG-distilled (480p/720p I2V), step-distilled 480p I2V 8/12 steps (5 déc. 2025), sparse 720p I2V ; certaines annoncées « coming soon » au README lu.
- GGUF communautaire : runtime ComfyUI-GGUF/sd.cpp selon variante, licence Tencent inchangée, aucun gain CPU prouvé pour 8,3B+7B encodeur.
- Plancher officiel inchangé : 14 Go VRAM avec offloading ; les chiffres 6-12 Go sont communautaires (Wan2GP/ComfyUI), à étiqueter comme tels.
- Ici : pack minimal FP8 ≈8,3+9,4+2,5+0,44 ≈20,6 Go > RAM totale 7,8 Go. Exclu.

## Déroulé pas à pas (PC GPU uniquement)
1. Sur 12 Go VRAM : 480p FP8 distillé + offload + VAE tiling, tester 81 puis 121 frames.
2. Sur 16 Go : 720p I2V CFG-distilled FP8 ; sur 24 Go : 720p fp16 sans offload agressif.
3. Mesurer VRAM pic et temps réel du premier clip avant de promettre un délai.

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
