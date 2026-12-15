# CogVideoX : prompt anglais long et optimisation

CogVideoX est entraîné sur prompts longs anglais ; le README recommande une optimisation par LLM (GLM-4 par défaut, remplaçable) avant génération.

## Chiffres et verdict vérifiés
- Limites : 226 tokens (2B/5B), 224 tokens (1.5-5B) ; français direct = dégradation annoncée, traduire d'abord.
- Structure utile : sujet + action unique + décor + lumière + mouvement caméra + style, en phrases détaillées.
- Un clip = 6 s (ou 5/10 s en 1.5) : une seule action, pas de scénario multi-plans dans un prompt.
- Texte dans l'image : non fiable sur CogVideoX ; ajouter titres au montage motion design.
- Garder prompt EN exact + seed + variante dans le journal pour reproduire.

## Déroulé pas à pas (PC GPU uniquement)
1. Traduire le brief FR en prompt EN long, vérifier ≤226 tokens.
2. Tester seed fixe, ajuster un élément à la fois (action, caméra, lumière).
3. QA : cohérence temporelle 8 fps (saccades possibles), mains, visages ; interpoler au montage si besoin en l'annonçant.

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
