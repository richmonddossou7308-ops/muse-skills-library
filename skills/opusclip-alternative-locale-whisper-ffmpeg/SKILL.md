# Alternative locale à OpusClip — même résultat livrable, zéro filigrane

## Pourquoi cette route est la route par défaut
- OpusClip Free : filigrane, licence non-commerciale, export 3 jours.
- OpusClip payant : dès 15 USD/mois, carte Stripe, Bénin non listé.
- Outils locaux déjà installés : Whisper, ffmpeg, Remotion/HyperFrames.
- Résultat local : 720x1280, sans filigrane, commercial, illimité,
  hors ligne, aucun compte, aucun crédit, aucune expiration.

## Ce que le local ne fait pas tout seul
- Pas de détection automatique de moments viraux type ClipAnything.
- Pas de Virality Score : le tri est humain/agent, assumé comme tel.
- Le repérage se fait par transcription + lecture + écoute ciblée.
- En échange : contrôle total du contexte, aucune coupe trompeuse.

## Pipeline complet
1. Inventaire : ffprobe durée, résolution, pistes audio de la source.
2. Transcription Whisper FR avec horodatages mot à mot.
3. Repérage : chercher accroches, phrases autonomes, chiffres,
   révélations, questions ; noter timecodes début/fin propres.
4. Sélection : 3 à 8 candidats, chacun compréhensible seul,
   fidèle au propos, utile à l'audience visée.
5. Découpe ffmpeg aux frontières de phrases, jamais au milieu
   d'un mot ; garder 0,2 à 0,4 s de respiration aux bords.
6. Recadrage vertical 720x1280 : sujet centré, suivi manuel
   par segments si la caméra bouge, fond flou seulement si assumé.
7. Captions animées Remotion/HyperFrames depuis la transcription
   corrigée, mot surligné synchronisé à la voix.
8. Audio : loudnorm, niveau fort et égalisé, aucun souffle ajouté.
9. Habillage : titre accrocheur court, identité visuelle constante,
   texte contenu dans ses panneaux, zones sûres respectées.
10. Export 720p, contrôle frames début/milieu/fin, durée, poids.
11. Légende structurée, hashtags, question d'audience, cover
    depuis une vraie frame expressive.

## Commandes de base (à adapter, jamais de secret en dur)
- Durée : ffprobe -v error -show_entries format=duration
- Découpe précise : ffmpeg -ss DEBUT -to FIN -i source.mp4
  -c:v libx264 -c:a aac clip.mp4
- Vertical : scale/crop vers 720x1280 selon le cadrage choisi.
- Volume : filtre loudnorm puis mesure de contrôle.
- Toujours vérifier le fichier produit, pas seulement la commande.

## Quand OpusClip gratuit peut quand même servir
- Repérage rapide sur 60 min de source maximum par mois.
- Comparer ses candidats aux nôtres, noter les timecodes.
- Puis refaire les clips retenus en local depuis la source propre.
- Jamais publier l'export filigrané, jamais le découper pour
  faire disparaître le filigrane.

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
