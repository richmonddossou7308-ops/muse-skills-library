# CogVideoX1.5-5B : 720p natif, 5-10 s

CogVideoX1.5-5B (8 nov. 2024, diffusers 15 nov.) : 1360×768, frames 16N+1 N≤10 défaut 81, 16 fps, 5 ou 10 s ; I2V résolution flexible min 768, max 1360, multiple de 16.

## Chiffres et verdict vérifiés
- VRAM officielle : SAT BF16 76 Go ; diffusers BF16 dès 10 Go, INT8 torchao dès 7 Go, optimisations complètes A100/H100.
- Temps officiel 50 steps, vidéo 5 s : ~1000 s A100, ~550 s H100 — beaucoup plus lent que 5B 720×480, à annoncer avant tout engagement.
- Prompt anglais ≤224 tokens ; aucun audio.
- C'est la seule variante CogVideoX au format proche 720p natif ; 2B/5B restent 720×480 à upscaler.
- Ici CPU : exclu (poids ≈21-22 Go, aucun mode CPU officiel).

## Déroulé pas à pas (PC GPU uniquement)
1. pip install -U diffusers transformers accelerate imageio-ffmpeg  # Python 3.10-3.12, torch CUDA BF16
2. CogVideoXPipeline / CogVideoXImageToVideoPipeline 'zai-org/CogVideoX1.5-5B(-I2V)', sequential offload, VAE tiling, 81 frames, fps=16, cadrer 720×1280 au montage si vertical.
3. Comparer temps réel vs HunyuanVideo-1.5 720p avant de choisir pour une série de clips.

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
- GitHub zai-org/CogVideo (ex-THUDM/CogVideo, redirection) et model cards Hugging Face zai-org/CogVideoX-2b, -5b, -5b-I2V.
- README officiel : 2B 6 août 2024, 5B 27 août 2024, 5B-I2V 19 sept. 2024, CogVideoX1.5-5B 8 nov. 2024 ; tableau VRAM/temps/licences du README.
- MODEL_LICENSE officiel zai-org/CogVideo pour les 5B ; Apache-2.0 pour code + 2B.
- Ne pas utiliser les comparatifs/blogs pour les chiffres : relire README + licence du checkpoint exact.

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
