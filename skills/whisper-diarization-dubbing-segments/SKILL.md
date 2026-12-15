---
name: whisper-diarization-dubbing-segments
description: "Use when preparing speaker-labelled dubbing segments with WhisperX and pyannote. Not for same-language karaoke captions or identifying people biometrically."
---

# Whisper + diarisation : segments de doublage par locuteur

## Quand l'utiliser / Ne pas l'utiliser
- Use when : plusieurs locuteurs, il faut qui parle quand avant traduction
  et TTS par voix, avec timecodes mot à mot.
- Not for : identifier une personne par biométrie vocale, ni narration
  unique où faster-whisper seul suffit.
## Chaîne
1. Audio 16 kHz mono propre, séparation musique si fond dense.
2. faster-whisper large-v3, langue forcée, VAD, timestamps mot à mot.
3. Alignement forcé type WhisperX wav2vec2 pour resserrer les mots.
4. Diarisation pyannote : SPEAKER_00, SPEAKER_01, min/max locuteurs si connu.
   Modèles pyannote sous conditions, jeton Hugging Face gratuit parfois
   requis : demander avant usage, ne jamais coder un jeton en dur.
5. Fusion mots/locuteurs par recouvrement temporel, revue humaine des
   chevauchements, rires, interruptions, voix hors champ.
## Licences
- Whisper OpenAI et faster-whisper : MIT.
- WhisperX : BSD-2-Clause. pyannote.audio : MIT code, modèles sous
  conditions d'accès propres à chaque modèle.
## Sortie exploitable doublage
- Segments par tour de parole, pas coupés au milieu d'une phrase sauf
  souffle long ; durée, locuteur, texte, confiance, drapeaux doute.
- Noms réels seulement si confirmés ; sinon étiquettes neutres.
- Segments trop longs découpés aux pauses pour isochronie gérable.
## Pièges
- Langue auto-détectée fausse sur fon/yoruba : forcer ou transcrire main.
- Musique forte : diarisation confond chanteur et locuteur.
- Chevauchements : marquer à revoir, ne pas attribuer au hasard.
## Critères qualité
- Échantillon 2 minutes vérifié main : attribution locuteur correcte.
- Aucun segment sans locuteur ni timecode avant traduction.
- Erreurs noms/chiffres corrigées dans le script, pas dans l'audio.
## Limites honnêtes
- Diarisation se trompe sur voix proches et enregistrements de téléphone.
- WER élevé langues peu dotées : budget relecture native obligatoire.

## Règles utilisateur non négociables
- Sortie vidéo 720p (720x1280 vertical ou 1280x720 paysage), jamais HD imposée.
- Aucun filigrane accepté : tout outil gratuit qui en incruste un est écarté,
  sauf accord explicite nommant cet outil et ce filigrane.
- La voix originale approuvée reste entière : ne jamais la découper mot à mot
  pour forcer une synchro, cela produit un bégaiement audible. On resynchronise
  l'image, le texte ou les segments entiers sur la voix, pas l'inverse.
- Consentement écrit de chaque personne dont on clone la voix ou dont on
  régénère le visage/bouche, avec périmètre (langues, durée, usage commercial).
  Sans consentement : voix générique licenciée, jamais imitation d'un tiers.
- Ne jamais inventer prix, noms, numéros, dates : les recopier caractère par
  caractère depuis la source approuvée et les vérifier à l'écoute finale.
- Signaler honnêtement GPU, crédits, files d'attente et limites de licence
  avant de lancer, pas après un échec.

## Livrables et traçabilité
- Fichier vidéo 720p final, audio doublé séparé en WAV, script cible approuvé.
- Rapport court : moteur et licence par étage, mesures QC, réserves connues.
- Segments sources et cibles archivés pour correction future sans tout refaire.
- Aucune publication avant validation explicite de la version exacte présentée.

## Faisabilité CPU sur la machine réelle (4 cœurs partagés, 7,8 Go RAM, ~2,1 Go dispo, aucun GPU)
- Règle : un seul modèle lourd à la fois, batch=1, segments courts, fermer le reste ;
  2,1 Go libres sont le vrai plafond, pas les 7,8 Go totaux. Mesurer RAM et temps
  sur pilote 30 s avant tout engagement de délai.
- CPU : faster-whisper small int8 1477 Mo RAM au benchmark officiel (i7 8 threads, 13 min en 1 min 42) ; ici plus lent et plafond ~2,1 Go dispo : base/small, batch 1, VAD. Alignement wav2vec2 + pyannote ajoutent RAM et temps : tester sur 2 min, sinon diarisation manuelle sur courts formats. Large-v3 local exclu.
