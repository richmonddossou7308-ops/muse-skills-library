# Fliki API Premium : REST officiel, aucun local, clé à ne pas créer sans accord

## Faits vérifiés à ne jamais contredire
- Vérifié le 13 déc. 2026 sur sources officielles : fliki.ai/pricing, fliki.ai/frequently-asked-questions, fliki.ai/tutorials/credits (maj 2 déc. 2026), fliki.ai/voices/french, fliki.ai/terms, fliki.ai/llms.txt, developer.fliki.ai.
- Free : 3 crédits/mois (PAS 36/mois ; 36 = total annuel 3×12), sans carte, 300 voix, aucune ultra-réaliste, export vidéo 720p AVEC filigrane Fliki, aucun droit commercial, pas d'API, pas de clonage, pas de clips vidéo IA, pas d'avatar.
- Standard : 28 $/mois ou 21 $/mois en annuel, 180 crédits/mois, 1 000 voix (500 ultra-réalistes), 1080p, vidéos 15 min, 1 clone, sans filigrane, droits commerciaux, pas d'API.
- Premium : 88 $/mois ou 66 $/mois en annuel, 600 crédits/mois, 2 000+ voix, 1080p, 3 clones, tous avatars, API incluse. Enterprise sur devis annuel.
- Audio MP3 Free sans filigrane selon la page voix officielle, mais toujours sans licence commerciale : inutilisable tel quel dans une pub publiée.
- Paiement USD par carte majeure, GPay, Apple Pay, wallets locaux des pays supportés ; Mobile Money béninois non mentionné officiellement, ne pas le promettre.
- SaaS navigateur uniquement, interface en anglais, compte requis pour générer ; aucun CLI, MCP ou installation locale officiels.
- Règles utilisateur : aucun filigrane livrable, budget zéro sauf accord explicite, aucun compte/paiement/clé sans accord, un seul compte (multi-comptes interdit par les terms, ban possible).

## API officielle existante
- Documentation officielle sur developer.fliki.ai : API REST vidéo, templates, text-to-speech et audio.
- Exemple officiel : POST vers api.fliki.ai/v1/generate/video avec en-tête Authorization Bearer et clé personnelle.
- Flux annoncé : envoyer la demande, interroger le statut, récupérer le fichier terminé.
- La clé se crée dans l'onglet Automation de l'app, choix API, après connexion au compte.
- L'usage API consomme les mêmes crédits que l'app, sans contrat ni tarif séparé annoncé.
## Plan requis et incohérence officielle
- Pricing et FAQ concordent : API en Premium et Enterprise, absente de Free et Standard.
- Le fichier llms.txt dit API dès Standard : incohérence interne, retenir Premium tant que l'app ne prouve pas le contraire.
- Coût d'entrée réel : Premium 88 $ par mois ou 66 $ par mois en facturation annuelle, 600 crédits mensuels.
- Enterprise : volumes de crédits custom, limites relevées, facturation sur facture, sur devis annuel.
- Aucune clé gratuite, aucun palier développeur gratuit officiel trouvé le 13 déc. 2026.
## Intégrations et automatisation
- Zapier et Make dès Standard selon le pricing, utiles sans API mais toujours dans un abonnement payant.
- Publication directe YouTube et TikTok depuis l'éditeur en payant, 0,5 crédit par publication.
- Limites de publication : 50 par mois en Standard, 120 en Premium selon la page crédits.
- Bulk create et templates de marque en payant, à évaluer seulement si un volume réel le justifie.
- Ne jamais automatiser la création de comptes ou contourner les quotas : un compte par utilisateur selon les terms.
## Local, CLI, MCP : verdict
- Aucune installation locale officielle, aucun CLI officiel, aucun serveur MCP officiel trouvés.
- Service entièrement web, pas d'application mobile dédiée, navigateur moderne requis, Chrome recommandé.
- Donc rien à installer sur le PC Muse pour Fliki ; les outils locaux restent Whisper, ffmpeg, Remotion et les TTS installés.
- Toute intégration future passerait par un connecteur API avec clé fournie par l'utilisateur après accord explicite.
- Ne jamais demander ni stocker la clé en clair dans un fichier de skill ou un script versionné.
## Décision pour l'utilisateur
- Budget zéro actuel : API Fliki hors de portée, ne pas la présenter comme gratuite ou incluse en Standard.
- Si un jour Premium est envisagé, chiffrer le coût par minute voix et par export avant signature annuelle.
- Comparer avec les API déjà connectées et les chaînes locales gratuites avant tout engagement de 792 $ annuels.
- En attendant, Fliki reste un SaaS manuel d'essai, pas un maillon automatisé de production.

## Checklist avant usage
- Revérifier le plan API requis dans l'app avant tout chiffrage client.
- Tester les limites de débit seulement avec une clé fournie volontairement.
- Journaliser les crédits consommés par appel dès le premier test payant.

## Sources officielles (13 déc. 2026)
- https://fliki.ai/pricing
- https://fliki.ai/frequently-asked-questions
- https://fliki.ai/tutorials/credits
- https://fliki.ai/voices/french
- https://fliki.ai/terms
- https://developer.fliki.ai
