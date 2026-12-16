---
name: clone-voix-propre-narrateur-animation
description: "Activer quand [nom] veut sa propre voix clonée comme narrateur d'animation ou de série : échantillon 1-2 minutes, consentement, nettoyage écho seul sans embellissement, budget crédits ElevenLabs vérifié avant génération, QA Whisper et synchronisation image sur prise entière. Ne pas activer pour une voix off féminine de pub type Bella, un clone de tiers sans consentement documenté, ni le choix général d'un modèle de conversion vocale."
---

# Clone de sa propre voix — narrateur d'animation

## Règle absolue
Clonage uniquement de la voix propre de l'utilisateur, ou d'une personne
avec consentement documenté explicite pour cet usage. Jamais la voix
d'un tiers, jamais d'usurpation, jamais de contournement de vérification
d'identité d'un fournisseur. Aucune génération payante sans budget de
crédits compté et accord explicite sur le montant.

## Principe du guide, corrigé
Le secret « retirer seulement l'écho, ne pas embellir » est juste :
un clone apprend l'échantillon tel quel, réverbération comprise.
L'embellissement (EQ créative, excitation, compression lourde,
« enhance » en ligne) dénature le timbre et peut créer des artefacts
que le clone reproduit. Mais le vrai secret est en amont : enregistrer
dans une pièce mate plutôt que corriger après. La déréverbération ne
récupère jamais un enregistrement de salle de bain.

## Échantillon : ce qu'exige ElevenLabs (doc officielle, revérifier)
- Clone instantané (IVC) : 1 à 2 minutes de bonne audio recommandées,
  minimum 10 s au total, fichiers d'au moins 5 s ; au-delà de 2-3 min,
  peu de gain et stabilité parfois moindre. Prêt quasi immédiatement.
  Peut peiner sur les accents inhabituels ; accent et ton figés après
  création.
- Clone professionnel (PVC) : 30 à 180 minutes, modèle dédié entraîné,
  fine-tuning habituellement 3 à 6 heures, fidélité supérieure.
  Réservé à sa propre voix avec vérification parlée.
- Format recommandé : MP3 192 kbps ou plus. WAV non compressé
  n'améliore pas le clone selon la doc. Un seul locuteur, aucun bruit
  de fond, aucune réverbération, volume et ton constants, pas de longs
  silences, pas de musique.
- Plans (tarifs publics décembre 2026, revérifier avant tout achat) :
  IVC dès Starter, PVC dès Creator ; plan gratuit sans clonage ni
  licence commerciale. TTS web : 1 crédit par caractère, environ
  1 000 caractères ≈ 1 minute de parole. Voice Isolator :
  environ 1 000 crédits par minute. Compter les caractères du texte
  exact avant génération, jamais estimer de mémoire.

## Enregistrement téléphone (protocole)
1. Pièce petite et mate : chambre avec rideaux, placard de vêtements,
   ou couverture derrière le dos. Ventilateur, télé, rue : coupés.
2. Téléphone à 15-20 cm, légèrement de côté, jamais collé à la bouche.
   Mode avion pour éviter les interruptions. Enregistreur natif,
   qualité maximale, pas d'effet « amélioration » activé.
3. Lire le texte d'échantillon fourni (1-2 min) d'une traite, ton de
   narration naturel, ni chuchoté ni crié. Refaire une prise entière
   plutôt que recoller des morceaux de sessions différentes.
4. Écouter au casque : écho audible, plosives, bruits = refaire dans
   une pièce plus mate avant tout traitement.
5. Garder l'original intact ; tout nettoyage produit un nouveau fichier.

## Nettoyage écho seul, en local d'abord
Ordre de préférence, du moins destructeur au plus agressif :
1. Rien, si l'échantillon est déjà mat. C'est le meilleur cas.
2. FFmpeg léger : passe-haut 70-80 Hz, réduction de bruit douce
   (afftdn modéré ou arnndn/RNNoise), jamais de gate brutal qui coupe
   les fins de mots et les respirations.
3. noisereduce local (MIT ; vérifier l'installation sur la machine
   avant de le promettre) pour bruit stationnaire, force faible,
   comparaison A/B à niveau égalisé.
4. pedalboard local (vérifier l'installation sur la machine avant
   usage) pour compression très légère si le niveau varie ; aucune
   réverbération ajoutée, aucun « enhancer ».
5. Voice Isolator ElevenLabs seulement si le bruit dynamique résiste,
   en sachant son coût en crédits (voir « Échantillon » ci-dessus)
   et que l'audio part chez le fournisseur. Outils « remove echo free online » tiers : éviter,
   données vocales biométriques envoyées à un opérateur inconnu.
Méthode A/B : même extrait de 10 s, original et nettoyé nivelés au
même loudness, écoute casque ; retenir la version la plus naturelle,
pas la plus « propre » en silence. Vérifier qu'aucune syllabe n'a été
mangée par transcription faster-whisper locale comparée au texte lu.

## Budget et génération
1. Compter les caractères du texte final exact (espaces et ponctuation
   compris) : c'est le coût TTS web en crédits, à confirmer sur
   l'écran du fournisseur avant de cliquer.
2. Solde inconnu = le vérifier dans le compte par l'utilisateur ;
   ne jamais inventer un solde ni générer « pour voir ».
3. Test court d'abord : une phrase de 15-20 s avec noms propres et
   chiffres, écoutée et transcrite par Whisper, avant tout épisode.
4. Prise générée gardée entière : jamais découper mot à mot pour
   forcer la synchronisation ; les images 720×1280 suivent la voix,
   scènes calées sur les segments Whisper.
5. Mastering final : loudnorm deux passes vers environ -14 LUFS,
   plafond -1 dBTP, mesure rapportée ; musique 18-22 dB sous la voix.

## Alternative locale gratuite
Kokoro-82M et Piper TTS français (voix fr_FR-siwis) sont les routes
locales gratuites via les skills `kokoro-tts` et `piper-tts-local` :
vérifier l'installation réelle sur la machine avant de les promettre
hors ligne, puis prouver la voix choisie par relecture Whisper exacte.
Ce ne sont pas des clones de [nom], mais la route gratuite pour
brouillons et voix off générique. Un clone local de sa voix (CosyVoice, F5-TTS)
exige en pratique un GPU absent ici et des licences à vérifier ;
ne pas promettre un clone local de qualité sur ce CPU.

## QA avant publication
- Identité : la voix ressemble à [nom] sans caricature d'accent.
- Intelligibilité : transcription Whisper locale = texte prévu,
  noms Cotonou, [boulangerie], chiffres et prix exacts.
- Stabilité : pas de dérive de timbre entre début et fin d'épisode.
- Droits : plan et licence commerciale vérifiés pour l'usage visé ;
  mention IA si la plateforme ou le client l'exige.
- Fichier : durée, LUFS mesuré, aucun watermark, coins vérifiés.

## Voisines
evaluation-qualite-clone-vocal (scoring du clone),
conversion-voix-consentie-choix (choix de méthode), clean-audio
(nettoyage bruit d'un master vidéo), dessin-anime-depuis-voix-enregistree
(synchronisation), french-female-voiceover-natural (pubs féminines).
