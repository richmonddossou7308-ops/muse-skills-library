---
name: dubbing-pipeline-end-to-end-rask-alternative
description: "Use when replacing Rask AI end to end: Whisper transcription, translation, voice-preserved TTS, lip-sync, mix. Not for subtitles only or a single hosted API call."
---

# Pipeline doublage bout-en-bout type Rask AI

## Quand l'utiliser / Ne pas l'utiliser
- Use when : doubler une vidéo existante dans une autre langue en gardant
  voix, musique et bouche synchronisée, sans payer Rask AI / Sync.so.
- Not for : sous-titres seuls (skill sous-titres), voix off neuve sans
  image de bouche visible (pipeline plus simple), avatar parlant généré.
## Architecture en 6 étages, chacun remplaçable
1. Ingestion : extraire audio 16 kHz mono WAV pour ASR, garder master intact.
   Noter fps, durée exacte, résolution ; travailler en 720p dès l'entrée.
2. Transcription + diarisation : faster-whisper large-v3 (MIT, code et poids
   Whisper OpenAI MIT) + alignement mot à mot ; segments par locuteur.
3. Séparation : isoler voix source et piste musique/effets (M&E) avant TTS.
4. Traduction isochrone : traduire segment par segment avec budget durée.
5. TTS voix conservée : moteur choisi selon licence (voir skill dédiée).
6. Lip-sync puis mixage : bouche régénérée seulement sur plans bouche visible,
   mix voix doublée + M&E, loudness mesuré, QC avant livraison.
## Contrat de données entre étages
- Un tableau segment : id, locuteur, t_start, t_end, texte source, texte
  cible, durée cible, fichier TTS, statut QC. Aucun étage ne devine.
- Timecodes en secondes flottantes, jamais arrondis avant le mix final.
- Chaque segment garde son audio entier ; réenregistrer un segment fautif
  plutôt que recoller des mots.
## Ordre économique (gratuit d'abord)
- Pilote 20-30 s représentatif (gros plan bouche + musique + 2 locuteurs)
  validé avant de lancer la vidéo entière : évite de brûler GPU/crédits.
- Plans sans bouche visible (dos, foule, produit) : pas de lip-sync, simple
  remplacement audio, économie majeure de calcul.
- Réutiliser transcription et M&E pour toutes les langues cibles.
## Paramètres de départ réels
- ASR : faster-whisper, compute_type float16 sur GPU, int8 sur CPU,
  beam_size 5, vad_filter activé, language forcée si connue.
- TTS : référence voix propre 6-30 s selon moteur, sans musique dessous.
- Lip-sync : clips courts par segment, visage détecté sur chaque frame.
## Pièges
- Traduire tout le texte d'un bloc puis découper : durées ingérables.
- Lip-sync sur vidéo compressée floue : bouche pâteuse, artefacts dents.
- Oublier la M&E : musique originale perdue ou voix source fantôme dessous.
- Chaîner 5 outils payants à crédits sans pilote : facture surprise.
## Critères qualité mesurables
- Offset voix/bouche médian inférieur à 80 ms sur segments bouche visible.
- Aucun segment cible dépassant sa fenêtre de plus de 10 % sans décision.
- Loudness final mesuré et rapporté (LUFS + true peak), pas estimé.
- Écoute complète au casque + haut-parleur téléphone avant livraison.
## Limites honnêtes
- Le gratuit local exige GPU ou patience CPU ; qualité lip-sync inférieure
  aux services hébergés haut de gamme sur gros plans difficiles.
- Licences modèles inégales : certains poids sont non commerciaux, vérifier
  chaque étage avant usage monétisé ou client.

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
- Verdict étages : transcription small/base CPU oui ; traduction texte CPU oui ; TTS léger CPU oui, clonage lourd non ; séparation courte possible avec risque RAM ; lip-sync local non réaliste (voir ci-dessous) : plans sans bouche, GPU gratuit Colab/Kaggle, ou service hébergé payant assumé.
- Whisper : benchmark officiel faster-whisper small int8, 13 min en 1 min 42 et 1477 Mo RAM sur i7-12700K 8 threads ; ici 4 cœurs partagés donc plus lent, RAM proche du plafond : base/tiny si mémoire tendue, jamais large-v3 local.
- Lip-sync : MuseTalk exige GPU (4 Go VRAM min testé, 8 s en ~5 min sur RTX 3050 Ti), LatentSync 8 Go (v1.5) à 18 Go VRAM (v1.6), Wav2Lip CPU très lent et licence non commerciale : aucun n'est un plan local viable ici.
