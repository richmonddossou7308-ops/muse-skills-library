# ZeroGPU — quota réel et place dans la chaîne gratuite (doc HF lue 13 déc. 2026)
## Quotas officiels Hugging Face (doc spaces-zerogpu)
- Non authentifié : 2 minutes GPU/jour, priorité de file basse.
- Compte gratuit : 5 minutes/jour, priorité moyenne.
- PRO : 40 minutes/jour extensibles en crédits prépayés (1 $ / 10 min) — paiement, accord explicite requis, par défaut NON.
- Team 40 min, Enterprise 60 min : hors périmètre utilisateur.
- Reset exactement 24 h après la première utilisation GPU, pas à minuit.
- Le quota restant influence aussi la priorité dans la file.
- Matériel : RTX Pro 6000 Blackwell, large = moitié 48 Go quota x1, xlarge = entier 96 Go quota x2 et file plus longue.
- Les Spaces Wan 2.2 I2V lus demandent xlarge : chaque seconde réservée coûte double.
## Traduction en clips Wan 2.2 I2V 5 s
- Réservation estimée ~35 s (6 steps, 480x832, 81 frames), ~46 s en Safe Mode, avant multiplicateur xlarge.
- Coût quota réel estimé : ~70-92 s par clip selon Safe Mode (formule du code, à mesurer).
- Anonyme 120 s : 1 clip/jour au mieux. Compte gratuit 300 s : ~3-4 clips/jour.
- Un échec/timeout peut quand même consommer la réservation : prévoir la marge, pas le compte exact.
- Guidance >1, steps 8, RIFE, durée >5 s : chaque levier mange le quota, les éviter par défaut.
## Gestion sans contournement (règles fermes)
- Interdit : multi-comptes, rotation d'identités/IP, duplication de Space pour reset le quota, scripts d'abus.
- Autorisé : attendre le reset 24 h, réduire steps/durée, choisir un Space large plutôt que xlarge s'il existe.
- Autorisé : basculer vers un autre outil gratuit de la chaîne, c'est la règle utilisateur depuis le 8 déc.
- Un compte HF gratuit unique, créé seulement avec l'accord explicite de l'utilisateur.
- Ne jamais payer PRO/crédits sans accord explicite chiffré.
## Place dans la chaîne gratuite vidéo
1. Flow / Google Vids : qualité et fluidité supérieures, quotas propres, d'abord.
2. LoreMotion et assimilés déjà validés dans la chaîne.
3. HF Space Wan 2.2 I2V communautaire : quand il faut du vrai I2V ouvert Apache-2.0, 3-4 clips/jour max.
4. Movoa : relais sans filigrane mais file gratuite ~1 h/clip.
5. CogVideoX en ligne et autres Spaces : relais selon quota du jour.
6. Motion design local : plan B toujours prêt si tout le gratuit tombe.
- Règle : un outil qui échoue ou quota épuisé = passer au suivant immédiatement, sans attendre ni payer.
## Planification honnête d'un montage
- Compter les plans de 5 s du storyboard avant de promettre un délai.
- Exemple : pub 30 s = 6 plans = 2 jours de quota HF gratuit à elle seule ; répartir sur la chaîne.
- Générer d'abord le plan héros/test, valider le style, puis les autres le même jour si quota.
- Noter heure de première utilisation pour connaître l'heure de reset du lendemain.
- Annoncer au client : nombre de clips possibles aujourd'hui, pas « illimité gratuit ».
## Avant chaque session
1. Vérifier quota restant et état Running du Space.
2. Relire app.py si le Space a changé (modèle, durée réservée, taille GPU).
3. Un clip test, mesurer quota avant/après et temps d'attente réel.
4. Décider : continuer ici ou basculer chaîne, selon chiffres mesurés.
5. Archiver prompts, seeds, paramètres et quota consommé dans le dossier projet.
## Sources
- https://huggingface.co/docs/hub/en/spaces-zerogpu.md (doc officielle, lue 13 déc. 2026)
- https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview/blob/main/app.py (formule de durée, xlarge)
## Checklist quota du jour
- Heure de première utilisation notée pour connaître le reset +24 h.
- Quota restant vérifié avant de promettre un nombre de clips.
- Coût par clip estimé avec taille GPU large ou xlarge du Space.
- Marge prévue pour un échec ou timeout consommant la réservation.
- Relais chaîne gratuite choisi à l'avance si quota insuffisant.
- Aucun multi-compte, aucune duplication anti-quota, aucun paiement sans accord.
- Compte rendu chiffré : clips obtenus, quota consommé, attente réelle.
