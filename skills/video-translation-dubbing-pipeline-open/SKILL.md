---
name: video-translation-dubbing-pipeline-open
description: Complete open video localization: Whisper transcription, translation, duration adaptation, cloned or neutral voice, lip-sync and subtitles, watermark-free. Use when translating an existing talking video into French or another language end to end. Not for certified legal translation or dubbing a person without rights.
---

# Full Video Translation and Dubbing Pipeline (Open)

## Quand l'utiliser
Use when : Traduire une vidéo parlée de bout en bout : transcription, traduction, voix, bouche, sous-titres.
Not for : Traduction certifiée, contenu sans droits, ou simple sous-titrage sans doublage (voir subtitle-translator).

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Droits sur la vidéo et consentement pour cloner la voix de l'orateur.
- Whisper/faster-whisper déjà en bibliothèque ; GPU recommandé pour large, CPU possible en petit modèle.
- Une brique voix (OpenVoice/CosyVoice) et une brique bouche (MuseTalk/LatentSync/InfiniteTalk).

## Étapes concrètes
1. Extraire l'audio, séparer voix et fond sonore si musique présente (media-demucs déjà présent).
2. Transcrire avec horodatages par mot ; corriger noms propres, chiffres et sigles à la main.
3. Traduire par segment de souffle en gardant un glossaire des termes récurrents.
4. Adapter la durée : raccourcir ou étoffer chaque réplique pour tenir dans le créneau original (isochronie).
5. Synthétiser la voix cible segment par segment, écouter, corriger prononciations.
6. Recaler chaque segment sur son créneau ; ne jamais étirer la voix au-delà d'environ 10 %.
7. Lip-sync seulement sur les plans où la bouche est visible ; garder l'image d'origine ailleurs.
8. Remixer avec le fond sonore d'origine ducké, ajouter sous-titres cible, exporter 720p.

## Paramètres et réglages documentés
- Garder la piste originale en référence muette pour comparer les silences.
- Segments courts : une réplique = un fichier voix = un créneau.
- Glossaire verrouillé avant traduction, pas après.

## Pièges fréquents
- Traduire le transcript brut sans correction : les erreurs Whisper deviennent des erreurs de doublage.
- Voix cible plus longue que le plan : bouche encore ouverte sur le plan suivant.
- Cloner une voix sans consentement, ou pour faire dire autre chose à une personne réelle identifiable.
- Oublier les textes à l'écran (prix, dates) qui restent dans la langue source.

## Critères qualité avant livraison
- Aucun chevauchement voix/plan, silences respectés.
- Même timbre et même niveau sur toute la vidéo.
- Sous-titres = ce qui est dit, pas une autre traduction.
- Contrôle natif ou relecture humaine de la langue cible avant publication.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Langues peu dotées : qualité ASR et TTS en chute ; prévoir relecture native.
- Plans de foule ou dos tourné : pas de lip-sync possible, assumer la voix off.
- Les licences code, poids et données d'entraînement sont trois choses
  différentes : vérifier les trois avant un usage commercial ou client.
- Aucun clonage de visage ou de voix sans consentement explicite de la
  personne ; jamais d'usurpation d'identité.
- Les chiffres GPU/licence ci-dessus viennent des docs publiques lues ;
  revérifier la page officielle avant une production coûteuse.

## Checklist de production
- Brief écrit : objectif, public, langue, durée, format 720p, date de livraison.
- Droits vérifiés : visage, voix, musique, images, textes affichés.
- Script relu à voix haute et chronométré avant synthèse.
- Voix validée en entier avant animation ou lip-sync.
- Premier segment de 5 à 10 s validé avant le lot complet.
- Sous-titres relus en muet, orthographe et chiffres contrôlés.
- Mix écouté au casque et sur haut-parleur de téléphone.
- Export 720p mesuré : durée, résolution, poids, aucun filigrane.
- Licence de chaque brique notée dans le dossier projet.
- Version livrée archivée avec son script et ses réglages exacts.

## Sources publiques lues
READMEs Whisper, MuseTalk, LatentSync, OpenVoice, CosyVoice lus 2026-12-12.
