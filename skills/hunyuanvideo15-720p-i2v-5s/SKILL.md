# HunyuanVideo-1.5 : clip I2V 720p de 5 s

Réglages officiels 720p I2V : CFG 6, flow shift 7, 50 steps ; variante CFG-distilled : CFG 1, shift 7, 50 steps obligatoires, ~2× plus rapide.

## Chiffres et verdict vérifiés
- Défaut officiel : 121 frames (≈5 s à 24 fps), résolution 480p ou 720p, aspect_ratio paramétrable (9:16 pour 720×1280).
- Sparse attention : seulement modèles 720p, exige flex-block-attn et GPU série H selon README ; ne pas l'activer sur carte grand public sans test.
- Cache inference officiel : ~2× annoncé ; SageAttention optionnel, désactive flex-block-attn.
- Prompt rewriting officiel = serveur vLLM/Gemini optionnel ; sans endpoint, --rewrite false, prompt long détaillé écrit à la main (handbook officiel EN).
- Aucun audio : ajouter voix off entière + sons d'action au montage, jamais découper la voix.

## Déroulé pas à pas (PC GPU uniquement)
1. Préparer image de départ nette 720×1280, sujet entier dans le cadre, aucun texte à générer si possible.
2. Lancer 720p I2V, 121 frames, seed fixe, un seul mouvement caméra par clip de 5 s.
3. QA frames début/milieu/fin : identité, mains, texte déformé, flicker ; régénérer plutôt que corriger au montage.
4. Enchaîner les clips 5 s dans ffmpeg/Remotion avec voix synchronisée aux apparitions.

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
