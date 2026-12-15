---
name: talklip-lip-reading-expert
description: >-
  Use when evaluating or explaining TalkLip-style lip-reading-expert guidance and reading intelligibility of generated lips. Not as a turnkey installable pipeline (no official code found in verification), not for commercial delivery, not when SyncNet scores alone are requested.
---

# TalkLip Lip-Reading Expert

TalkLip (CVPR 2023, Wang et al.) guide la génération par un expert de lecture labiale gelé : l'objectif n'est pas seulement « ça bouge en rythme », mais « on peut lire les mots sur les lèvres ».

## Quand l'utiliser

- evaluating or explaining TalkLip-style lip-reading-expert guidance and reading intelligibility of generated lips. Not as a turnkey installable pipeline (no official code found in verification), not for commercial delivery, not when SyncNet scores alone are requested.
- Ne pas l'utiliser : hors périmètre décrit.

## Statut et licence — honnêteté d'abord

- Vérification : le papier et ses résultats sont publics ; aucun dépôt officiel de code clairement identifié lors de cette recherche (les listes de ressources laissent la case code vide).

- Sans code officiel ni licence, ne pas promettre une installation TalkLip clé en main ni copier un fork non vérifié.

- Usage de cette skill : comprendre le principe, évaluer l'intelligibilité, et décider si un modèle disponible mérite d'être jugé aussi sur la lisibilité labiale.

## Principe documenté

- Expert de lecture labiale pré-entraîné en auto-supervisé audio-visuel, gelé pendant la génération, qui pénalise les bouches illisibles.

- Apprentissage contrastif pour la synchro labiale et encodeur audio transformer tenant compte des dépendances temporelles globales.

- Résultats papier : amélioration d'intelligibilité rapportée de plus de 38 % de WER sur LRS2 et 27,8 % d'accuracy sur LRW face aux méthodes comparées — chiffres du papier, pas une promesse sur nos vidéos françaises.

## Évaluation d'intelligibilité (applicable sans TalkLip)

- Test muet humain : montrer la vidéo sans son à 2-3 personnes, faire transcrire 5 phrases courtes ; compter les mots justes.

- Phrases pièges : bilabiales (p/b/m), voyelles ouvertes/fermées, chiffres ; en français, tester « papa », « maman », « bonjour ».

- Comparer modèles A/B sur les mêmes phrases et mêmes lecteurs ; noter WER humain approximatif par modèle.

- Croiser avec LSE-C/LSE-D : un bon LSE avec bouche illisible reste un échec pour un doublage.

## Limites honnêtes et pièges

- Les métriques classiques (SSIM, PSNR, LSE-C) ne mesurent pas directement l'intelligibilité : c'est le point de départ du papier.

- Un expert de lecture entraîné surtout sur données anglaises (LRS2/LRW) peut mal juger des visèmes français.

- Ne pas confondre bouche très articulée (exagérée) et bouche lisible et naturelle.

## Critères qualité mesurables

- Transcription muette : taux de mots reconnus rapporté par modèle et par phrase.

- Fermetures bilabiales présentes sur 100 % des p/b/m échantillonnés.

- Aucune exagération caricaturale signalée par les lecteurs tests.

- Rapport d'évaluation joint à la livraison si le choix de modèle est contesté.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **NON INSTALLABLE tel quel**.
- Aucun code officiel identifié : rien à mesurer en RAM/vitesse. Utiliser le principe d'évaluation d'intelligibilité, pas un pipeline.
- Supérieur à Wav2Lip et faisable ici : DH_live_mini (skill déjà présente, 128 visage, 39 Mflops/frame, MIT, sans entraînement) est le candidat CPU n°1 à tester ; limite Linux : synthèse hors ligne non supportée selon README, démo web oui, logo/autorisation commerciale web à vérifier.
- Ultralight Digital Human (déjà présent) : visage 160 et inférence mobile légère, mais entraînement individuel GPU et licence sans fichier LICENSE.
- MuseTalk 1.5 : supérieur en qualité et MIT commercial, mais GPU 4 Go VRAM documenté et checkpoint ~3,4 Go, donc hors production sur cette VM.
- Wav2Lip reste la baseline doublage vidéo existante faisable CPU, non commerciale, patch 96×96 flou.
- Installer des skills seulement ici : aucun modèle, poids, compte, clé ou paiement sans accord explicite de l'utilisateur.
- Avant toute installation réelle : vérifier espace disque, créer un environnement isolé compatible, tester 5 s français avec bilabiales, mesurer temps et RAM pic.
- Annoncer le délai extrapolé mesuré avant de lancer une durée complète ; ne jamais promettre du temps réel CPU sans mesure.
- Fermer les traitements concurrents pendant un run CPU pour protéger les ~2,1 Go disponibles.
- Si la RAM sature ou le swap démarre : arrêter proprement, réduire batch/résolution, ou changer de candidat.
- Rapport final : candidat retenu, licence, temps mesuré, RAM pic, qualité comparée à Wav2Lip sur mêmes frames.

## Checklist finale avant livraison
- Fichier relu en entier à vitesse normale sur téléphone ou équivalent 720p.
- Début, milieu et fin vérifiés : synchro, identité, artefacts, silences.
- Durée, résolution, fps, taille et absence de filigrane mesurés et rapportés.
- Licence du modèle et usage permis écrits noir sur blanc pour l'utilisateur.
- Réserves restantes nommées précisément, sans minimiser les défauts visibles.
