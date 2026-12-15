---
name: dubbing-subtitles-qc
description: "Use when dubbed video also needs subtitles matching the dubbed audio. Not for translating subtitles without a dub or same-language captions only."
---

# Sous-titres du doublage : cohérence et QC

## Quand l'utiliser / Ne pas l'utiliser
- Use when : version doublée livrée avec sous-titres langue cible, ou
  sous-titres source en secours quand le doublage est imparfait.
- Not for : sous-titres seuls sans doublage, ni transcription brute ASR
  publiée sans relecture.
## Règle d'or
- Les sous-titres doivent correspondre à ce qui est dit dans le doublage,
  pas à la traduction écrite initiale si l'isochronie l'a modifiée.
  Régénérer ou corriger les cues depuis le script doublé final approuvé.
## Méthode
1. Partir des segments doublés validés : texte exact, t_start, t_end.
2. Découper en cues lisibles : 1-2 lignes, environ 42 caractères par
   ligne maximum en repère broadcast, vitesse de lecture surveillée.
3. Locuteur indiqué seulement si ambiguïté réelle, pas à chaque cue.
4. Nombres, prix, noms identiques à l'audio, vérifiés caractère par caractère.
5. Export SRT/VTT sidecar plus version incrustée si demandée, zone sûre
   verticale respectée (bas et rail droit dégagés).
## QC spécifique doublage
- Cue qui commence avant la voix ou finit après la bouche fermée.
- Sous-titre qui révèle une chute avant qu'elle soit dite.
- Traduction sous-titre plus complète que l'audio : spectateur confus.
- Diacritiques fon/yoruba perdus à l'export : vérifier encodage UTF-8.
## Pièges
- Réutiliser les timecodes source après retiming des segments.
- Cues trop longues parce que le segment doublé est dense.
- Incruster sur visage ou produit en 9:16.
## Critères qualité
- Lecture muette complète compréhensible, lecture avec son cohérente.
- Zéro cue orpheline, zéro chevauchement, ordre chronologique strict.
- Fichier sidecar livré même si version incrustée fournie.
## Limites honnêtes
- Sous-titres et doublage divergent parfois volontairement (condensation) :
  l'assumer et rester cohérent, ne pas mélanger deux traductions.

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
- Sous-titres et QC texte : CPU léger, aucun GPU. Seule la retranscription WER éventuelle hérite des limites Whisper small/base ci-dessus.
