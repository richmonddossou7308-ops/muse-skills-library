# OpusClip — API, MCP, prix, Bénin (vérifié 13 déc. 2026)

## Prix officiels en USD
- Free : 0, 60 crédits/mois, filigrane, non-commercial, export 3 jours.
- Starter : 15/mois, mensuel seulement, 150 crédits, sans filigrane,
  éditeur, 9:16, export 30 jours, licence commerciale.
- Pro : 29/mois ou 14,50/mois en annuel (174/an), 300 crédits/mois
  par pack, 2 sièges/pack, formats 9:16/1:1/16:9, scheduler,
  export Premiere/DaVinci, B-roll IA, dubbing, API et MCP.
- Business : prix custom sur contact, volume, sièges, API.
- Max : 1 500 crédits/mois/pack, vendu via Agent Opus.
- Reconfirmer tout prix au checkout avant accord ; promos variables.

## API officielle
- REST API publique documentée sur help.opus.pro (api-reference).
- Authentification : clé Bearer créée dans le dashboard.
- Accès : Pro (Beta) ou Business selon la doc API officielle ;
  la page pricing affiche API dès Pro. Starter et Free : non.
- Plafond Pro Beta/Max : 15 h soit 900 crédits API par mois
  et par workspace, minimum 10 crédits par projet API,
  4 projets concurrents, 30 requêtes/minute par clé.
- Au plafond : erreur 403 jusqu'au 1er du mois UTC suivant ;
  l'app web reste utilisable.
- Aucune clé ne doit être créée sans accord explicite utilisateur.

## MCP officiel
- Serveur hébergé : https://mcp.opus.pro/mcp, OAuth, pas de clé.
- Rien à installer localement ; npx @opusclip/mcp n'est qu'un
  lanceur vers le service hébergé, pas un modèle local.
- 44 outils annoncés (workflow + médias) dans l'aide officielle.
- Tout compte peut voir le catalogue ; appeler un outil exige
  Pro Beta, Max ou Business, sinon invite à upgrader.
- Connecteur Claude séparé, outils workflow seulement,
  publication à confirmer par l'humain dans OpusClip.
- Aucun usage MCP gratuit de production n'existe.

## Installation locale : verdict
- Aucun poids, aucun modèle, aucune CLI locale officielle de clipping.
- SaaS web + apps iOS/Android officielles seulement.
- L'équivalent local reste Whisper + ffmpeg + Remotion.

## Bénin et paiement
- Bénin absent de la liste officielle des 99 pays supportés ;
  la page dit accès possible partout mais support limité à la liste.
- Paiement par Stripe, carte de crédit ; seuls les moyens
  supportés par Stripe sont acceptés selon l'aide officielle.
- UPI : Inde seulement. ACH/virement : Business seulement.
- Aucun Mobile Money MTN/Moov/Celtiis mentionné officiellement.
- Essai sans carte annoncé pour les pays servis à pleine capacité :
  non garanti depuis le Bénin.
- Frais payés non remboursables selon les Terms, revue au cas par cas.
- Décision d'achat = accord explicite + carte internationale,
  jamais d'abonnement lancé en silence.

## Faits vérifiés (sources officielles opus.pro / help.opus.pro, 13 déc. 2026)
- Free Forever : 60 crédits/mois, reset mensuel, aucun report.
- 1 crédit = 1 minute de vidéo originale importée ; post X = 3 crédits.
- Free : filigrane logo, export MP4 jusqu'à 1080p mais fenêtre 3 jours,
  médias expirés après 3 jours, 9:16 seulement, pas d'éditeur, pas de
  Virality Score, pas d'API/MCP.
- Licence Terms : gratuit = personnel non-commercial ; commercial = payant.
- Starter 15 USD/mois (150 crédits, sans filigrane) ; Pro 29 USD/mois ou
  14,50 USD/mois en annuel 174 USD (300 crédits/mois/pack) ; Business custom.
- Français supporté (fr, non-bêta) parmi 25+ langues ; 97 %+ annoncée vendeur.
- Paiement Stripe/carte seulement, aucun Mobile Money ; Bénin absent de la
  liste officielle des pays supportés.
- SaaS seulement : aucun modèle local, API/MCP payants (Pro Beta/Max/Business).

## Règles non négociables (utilisateur)
- Livrable vertical 720p (720x1280), aucun filigrane livré, budget zéro
  sauf accord explicite, aucun compte/paiement/clé sans accord.
- Ne jamais masquer, recadrer ou effacer un filigrane pour contourner
  la limite gratuite ou la licence non-commerciale.
- Aucun multi-compte pour regagner des crédits.
- Prix, contacts et dates exacts jamais inventés dans les visuels.
- Alternative livrable par défaut : Whisper + ffmpeg + Remotion/HyperFrames
  en local, sans filigrane, droits commerciaux, illimité.
