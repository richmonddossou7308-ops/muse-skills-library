# HunyuanVideo-1.5 : licence Tencent et territoires exclus

La licence 1.5 n'est ni MIT ni Apache-2.0 : Tencent Hunyuan Community License, même famille que HunyuanVideo-Avatar.

## Chiffres et verdict vérifiés
- Model card HF officielle : license other, license_name tencent-hunyuan-community, extra_gated_eu_disallowed: true.
- Texte LICENSE : l'accord ne s'applique pas dans l'Union européenne, le Royaume-Uni et la Corée du Sud ; usage hors territoire non licencié, y compris sorties selon les clauses de restriction.
- Seuil : >100 millions d'utilisateurs actifs mensuels le mois précédant la sortie (21 nov. 2025 pour 1.5) = licence séparée à demander à Tencent, discrétionnaire.
- Interdiction d'utiliser modèle/sorties pour améliorer un autre modèle IA ; notices et mentions requises en redistribution.
- Bénin : non exclu nommément, usage local/pub client envisageable sous réserve de relecture du LICENSE exact ; ne jamais promettre un usage UE/UK/Corée.

## Déroulé pas à pas (PC GPU uniquement)
1. Lire le fichier LICENSE du dépôt/checkpoint exact avant téléchargement, pas un résumé de blog.
2. Noter territoire de diffusion du client : si audience/serveur UE/UK/Corée, choisir un modèle Apache-2.0 (Wan, CogVideoX-2B).
3. Archiver version du checkpoint, date de lecture de licence et seed/prompt pour provenance.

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
