---
name: dubbing-african-languages-fon-yoruba-hausa
description: "Use when dubbing into Fon, Yoruba, Hausa, Wolof or Lingala with honest resource limits. Not for FR-EN dubbing or claiming fluent support that models do not have."
---

# Doublage langues africaines : fon, yoruba, haoussa, wolof, lingala

## Quand l'utiliser / Ne pas l'utiliser
- Use when : version fon (Bénin), yoruba, haoussa, wolof ou lingala d'une
  vidéo, avec validation par locuteur natif.
- Not for : promettre une qualité égale au FR/EN, ou publier sans relecture
  native : les ressources sont très inégales selon la langue.
## État réel des ressources (à revérifier avant chaque projet)
- Whisper large-v3 liste haoussa (ha), yoruba (yo), lingala (ln) ; le fon
  et le wolof n'y sont pas des langues de transcription fiables de base.
  Erreurs rapportées élevées : yoruba autour de 49 % WER sur benchmarks
  lus, wolof parfois au-delà de 100 % WER en base : transcription humaine
  ou modèle spécialisé indispensables pour ces cas.
- Meta MMS couvre 1100+ langues en ASR/TTS dont fon (mms-tts-fon), mais
  poids CC-BY-NC-4.0 : non commercial, voix unique par langue, pas de
  clonage de la voix de l'acteur.
- Meta NLLB-200 traduit fon (fon_Latn), yoruba, haoussa, wolof, lingala
  (lin_Latn) mais CC-BY-NC-4.0 aussi : recherche/non commercial seulement.
- Tonalité : fon et yoruba sont des langues à tons ; un TTS sans tons
  corrects change le sens. Les diacritiques du texte source comptent.
## Stratégie honnête par niveau
1. Niveau sûr : sous-titres langue cible relus par natif + voix FR gardée.
2. Niveau doublage voix générique : MMS-TTS non commercial ou voix native
   enregistrée au téléphone propre, calée segment par segment.
3. Niveau voix conservée : aucun moteur open source grand public ne clone
   proprement vers le fon à ce jour ; ne pas le promettre au client.
## Méthode
- Script cible écrit et relu par natif avant tout TTS, tons marqués.
- Pilote 15 s écouté par 2 natifs : intelligibilité, tons, registre.
- Segments courts, débit lent assumé, pauses aux changements de plan.
- Garder noms, prix, numéros en chiffres vérifiés à l'écoute.
## Pièges
- Orthographe sans diacritiques envoyée au TTS tonal : contresens.
- Mélange code-switching FR/fon réel des locuteurs effacé par le modèle.
- Licence NC ignorée pour une pub commerciale : blocage juridique réel.
- Confondre couverture annoncée et qualité : tester, mesurer, rapporter.
## Critères qualité
- Relecture native signée du script et écoute native du pilote.
- WER mesuré sur échantillon transcrit main si ASR langue cible utilisé.
- Mention claire au client : voix générique ou native, pas clone.
## Limites honnêtes
- Fon : pas de pipeline commercial gratuit complet voix conservée.
- La meilleure voie qualité reste souvent un locuteur natif enregistré.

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
- CPU : MMS-TTS modèles par langue petits et texte NLLB-200-distilled-600M envisageables en segments courts, mais licences CC-BY-NC et RAM à mesurer ; aucun clonage fon local réaliste.
- Whisper fon/wolof non fiable quelle que soit la machine : limite modèle, pas CPU. Relecture native reste l'étape critique, elle ne coûte pas de GPU.
