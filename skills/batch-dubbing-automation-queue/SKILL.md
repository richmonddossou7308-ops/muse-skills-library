---
name: batch-dubbing-automation-queue
description: "Use when dubbing many videos or languages in batch with resumable queues. Not for a single short video or bypassing platform quotas."
---

# Automatisation batch du doublage : file, reprise, idempotence

## Quand l'utiliser / Ne pas l'utiliser
- Use when : catalogue de vidéos, plusieurs langues par vidéo, production
  récurrente série ou boutique, calcul GPU à planifier.
- Not for : une vidéo unique de 30 s, ni contourner quotas/conditions
  d'un service hébergé par comptes multiples.
## Conception de file
- Unité de travail : segment ou vidéo-langue, état explicite en attente,
  en cours, fait, échec, à revoir ; reprise sans refaire les segments faits.
- Idempotence : relancer la même tâche ne duplique ni fichiers ni crédits ;
  clé = vidéo + langue + version script + moteur.
- Cache partagé : transcription, diarisation, M&E calculés une fois,
  réutilisés par toutes les langues cibles.
## Ordonnancement économique
1. Pilotes d'abord sur chaque langue et chaque voix.
2. Étages CPU (traduction, QC texte) pendant que GPU traite TTS/lip-sync.
3. Plans sans bouche visible hors file lip-sync.
4. Échecs isolés : un segment fautif ne bloque pas tout le catalogue.
## Garde-fous
- Budget crédits/GPU par lot, arrêt propre avant dépassement.
- Journal par tâche : moteur, licence, durée, coût, erreurs, version.
- Validation humaine par échantillon avant diffusion du lot entier.
- Sauvegarde scripts et segments validés hors machine éphémère.
## Pièges
- Paralléliser au-delà de la VRAM : échecs en cascade, temps perdu.
- Noms de fichiers ambigus entre langues et versions.
- Automatiser avant pilote validé : produire 100 vidéos fausses vite.
## Critères qualité
- Reprise après coupure prouvée sur un lot test.
- Rapport lot : réussis, échecs, coûts, segments à revoir.
- Échantillon QC humain par langue avant publication.
## Limites honnêtes
- Batch gratuit reste borné par GPU et quotas ; promettre un délai
  seulement après mesure du temps par minute sur pilote réel.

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
- Batch ici : file séquentielle obligatoire, parallélisme 1 pour modèles lourds, 4 cœurs partagés saturés vite. Débit réel mesuré sur pilote, jamais promis depuis benchmarks i7/GPU. Reprise et cache sont essentiels car chaque minute GPU gratuite économisée compte.
