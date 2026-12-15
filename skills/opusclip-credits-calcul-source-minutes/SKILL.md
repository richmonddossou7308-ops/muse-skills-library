# OpusClip — calcul de crédits en minutes de source

## Règle officielle
- 1 crédit = 1 minute de la vidéo originale importée.
- Exemple officiel : vidéo de 30 minutes = 30 crédits.
- Moins d'1 minute : arrondi à 1 crédit.
- Minutes partielles : arrondies vers le bas (4,5 min = 4 crédits).
- Le nombre de clips produits ou gardés ne change pas la facture.
- Post ou programmation sur X : +3 crédits par clip et par compte X.
- Certaines fonctions payantes ajoutent des crédits (dubbing 10/min,
  motion graphics 6/min, Auto SFX 7/min, upscale selon durée) :
  toujours lire le coût affiché avant de valider.

## Budgets par plan (officiel, 13 déc. 2026)
- Free : 60 crédits/mois = 60 min source, sans report.
- Starter : 150 crédits/mois = 150 min, 15 USD/mois.
- Pro : 300 crédits/mois/pack = 300 min, 29 USD/mois ou annuel.
- Max (via Agent Opus) : 1 500 crédits/mois/pack.
- Crédits payants mensuels : expirent à 60 jours (report un mois).
- Crédits annuels : valables 12 mois, total livré d'avance.

## Exemples concrets utilisateur
- Session GCI World de 2 h : 120 crédits = tout le gratuit de 2 mois,
  ou 80 % d'un mois Starter. Découper la timeframe utile d'abord.
- Concert de 150 s : environ 2 crédits de source, mais gratuit
  filigrané et non-commercial, donc test seulement.
- Concours d'éloquence, finale de 45 min : 45 crédits, presque tout
  le gratuit mensuel pour un seul événement.
- Série [chaîne] : déjà en clips courts, OpusClip
  n'apporte rien, montage local direct.

## Méthode avant tout envoi
1. Mesurer la durée source exacte avec ffprobe.
2. Choisir la timeframe utile (slider Processing timeframe) :
   retirer intros, pauses, silences longs avant de payer en crédits.
3. Calculer : minutes retenues arrondies = crédits de base.
4. Ajouter les options (X, dubbing, B-roll) seulement si nécessaires.
5. Vérifier le solde et la date de reset avant de lancer.
6. Après génération, télécharger dans la fenêtre d'export
   (3 jours Free, 30 jours Starter) et archiver localement.
7. Noter crédits dépensés, clips gardés, ratio réel dans le journal.

## Erreurs à éviter
- Envoyer 2 h pour garder 3 clips de 30 s : payer 120 pour 1,5 min utile.
- Re-soumettre la même vidéo entière pour un ajustement : re-facturé.
- Confondre crédits OpusClip (minute source) et Agent Opus (seconde générée).
- Oublier l'expiration : gratuit perdu au reset, médias Free à 3 jours.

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
