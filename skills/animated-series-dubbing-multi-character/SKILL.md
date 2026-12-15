---
name: animated-series-dubbing-multi-character
description: "Use when dubbing an animated series episode with several characters and recurring voices. Not for single narrator or live-action close-up lip-sync."
---

# Doublage série animée multi-personnages

## Quand l'utiliser / Ne pas l'utiliser
- Use when : épisode animé, plusieurs personnages récurrents, versions
  FR/EN ou autre, continuité de voix entre épisodes.
- Not for : présentateur unique face caméra, pub 30 s un seul locuteur.
## Bible de voix de série
- Fiche par personnage : voix moteur et réglages, référence approuvée,
  débit, registre, tics de langage, prononciation des noms, interdits.
- Même moteur et mêmes réglages sur toute la saison sauf décision tracée.
- Consentements des voix sources ou voix génériques licenciées, archivés.
## Méthode épisode
1. Diariser et attribuer chaque segment à un personnage, contrôle humain
   des chevauchements, rires, cris, chuchotements.
2. Traduire avec glossaire série : noms, lieux, formules récurrentes,
   blagues récurrentes adaptées une fois puis réutilisées.
3. TTS par personnage en segments entiers, jamais mot à mot.
4. Animation bouche stylisée : isochronie et ouvertures suffisent,
   pas de régénération réaliste qui dénaturerait le style.
5. Mix : M&E, effets, voix placées, loudness mesuré, QC épisode entier.
## Continuité et production
- Bibliothèque de segments validés réutilisables : salutations, réactions.
- Nommage strict épisode-scène-segment-personnage-langue-version.
- Pilote par personnage nouveau avant épisode complet.
## Pièges
- Deux personnages qui finissent avec la même voix TTS par défaut.
- Enfant doublé par voix adulte grave : rupture immédiate.
- Cris et rires synthétiques faibles : garder effets originaux licites.
- Glossaire qui dérive entre épisodes, noms prononcés différemment.
## Critères qualité
- Reconnaissance de chaque personnage à l'oreille, yeux fermés.
- Zéro réplique attribuée au mauvais personnage.
- Continuité glossaire vérifiée contre épisodes précédents.
## Limites honnêtes
- Émotions extrêmes restent le point faible TTS ; enregistrement humain
  ciblé parfois nécessaire pour scènes clés.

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
- CPU : TTS légers par personnage (Kokoro/Melo/Piper) réalistes en batch segment par segment ; clonage lourd par personnage non. Animation bouche stylisée évite le lip-sync GPU, atout majeur sur cette machine.
