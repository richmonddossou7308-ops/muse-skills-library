---
name: dubbing-translation-glossary-register
description: "Use when dubbing needs fixed names, prices, terms and register across segments/episodes. Not for general document translation without spoken timing."
---

# Glossaire et registre de traduction pour doublage

## Quand l'utiliser / Ne pas l'utiliser
- Use when : marques, lieux béninois, prix, formules récurrentes, série
  ou campagne multi-vidéos à doubler de façon cohérente.
- Not for : traduction documentaire libre sans contrainte orale.
## Contenu du glossaire vivant
- Terme source, forme cible écrite, forme phonétique pour TTS, interdit,
  contexte, validé par qui et quand.
- Nombres : prix F CFA, téléphones, dates, quantités, forme parlée cible.
- Registre : tu/vous, niveau familier ou soutenu, humour local adapté,
  formules d'accueil et de clôture récurrentes.
- Noms de personnages et lieux : orthographe et prononciation figées.
## Méthode
1. Extraire termes du script source avant traduction, pas après coup.
2. Valider pilote prononciation TTS de chaque terme sensible.
3. Appliquer glossaire segment par segment, contrôle automatique des
   formes interdites et des chiffres.
4. Toute modification glossaire versionnée, segments impactés listés.
## Spécifique contexte béninois francophone
- Garder noms de quartiers, marchés, plats, tissus sans les traduire
  littéralement ; expliquer seulement si audience cible l'exige.
- Code-switching FR/langue locale : décider garder, traduire, sous-titrer.
- Montants en F CFA prononcés clairement, jamais convertis sans demande.
## Pièges
- Glossaire créé mais non appliqué aux segments régénérés.
- Phonétique qui marche sur un moteur TTS et échoue sur un autre.
- Changer un nom en cours de saison sans corriger les épisodes livrés.
## Critères qualité
- Zéro variante non validée sur noms, prix, numéros dans l'audio final.
- Glossaire versionné joint au dossier de production.
## Limites honnêtes
- Glossaire ne remplace pas relecture native du script complet.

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
- Glossaire/registre : CPU léger, aucun modèle requis. Si traduction NLLB-200-distilled-600M locale, texte seul en petits lots, RAM à mesurer, licence CC-BY-NC rappelée.
