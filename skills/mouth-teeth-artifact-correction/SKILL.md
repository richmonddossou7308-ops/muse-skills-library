---
name: mouth-teeth-artifact-correction
description: >-
  Use when a lip-synced video shows double mouth, fused teeth, cut chin, mask edges, flicker or mouth moving in silence and a diagnosis-to-fix path is needed. Not for regenerating with a different model class, not for hiding artifacts with heavy blur.
---

# Mouth and Teeth Artifact Correction

Catalogue de défauts bouche/dents des modèles classiques et corrections dans le bon ordre : d'abord la cause (crop, pads, tracking), ensuite seulement la retouche.

## Quand l'utiliser

- a lip-synced video shows double mouth, fused teeth, cut chin, mask edges, flicker or mouth moving in silence and a diagnosis-to-fix path is needed.
- Ne pas l'utiliser : regenerating with a different model class, not for hiding artifacts with heavy blur.

## Diagnostic par symptôme

- **Double bouche / bouche déplacée** : lissage des détections ou tracking instable → Wav2Lip `--nosmooth`, stabiliser la source, visage plus grand.

- **Menton coupé** : boîte visage trop courte → augmenter pad bas (`--pads 0 20 0 0`), vérifier sur ouverture maximale.

- **Dents fusionnées/pâteuses** : patch 96×96 ou restauration trop agressive → modèle GAN vs non-GAN, restauration fidélité haute, ou accepter et réduire la taille du visage à l'écran.

- **Bord de masque visible** : zone inpaintée mal fondue → feather du masque bas-du-visage, égaliser grain/couleur avec le reste.

- **Flicker dents/peau** : restauration image par image → baisser l'agressivité, lisser temporellement avec prudence, ou abandonner la restauration.

- **Bouche active en silence** : audio de fond ou modèle sans gating → nettoyer l'audio de travail, vérifier les pauses, ne pas couper la voix en morceaux.

- **Lèvres qui ne ferment pas sur p/b/m** : synchro faible ou audio flou → test bilabiales, audio plus propre, autre checkpoint/modèle.

## Ordre de correction

1. Refaire le test 5 s en changeant un seul paramètre (pads, nosmooth, resize) ; noter chaque essai.

2. Corriger la source (fps constant, stabilisation, crop) avant d'accuser le modèle.

3. Ajuster restauration (version, w, masque) seulement après synchro validée.

4. Retouche locale (fondu, grain) en dernier recours, documentée comme telle.

5. Si le défaut persiste sur le plan entier, changer de plan ou de modèle et le dire franchement.

## Pièges

- Flouter toute la bouche pour cacher les dents se voit plus que le défaut initial en 720p.

- Sharpening global crée des halos sur les lèvres et les dents.

- Corriger frame par frame à la main sans cohérence crée un nouveau flicker.

- Barbe/moustache : les modèles classiques y inventent des textures ; tester tôt, prévenir l'utilisateur.

## Critères mesurables

- Zéro double bouche et zéro menton coupé sur échantillon 1 image/s + frames bilabiales.

- Dents séparées ou, à défaut, bouche lisible à taille réelle téléphone sans zoom.

- Silences francs : bouche au repos ; flicker absent à vitesse normale.

- Avant/après mêmes timecodes joints au rapport si correction lourde.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU**.
- Diagnostic et corrections paramètres/ffmpeg légers ; les régénérations suivent le verdict du modèle concerné.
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
