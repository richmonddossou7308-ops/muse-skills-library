---
name: dinet-visual-dubbing
description: >-
  Use when dubbing a high-resolution face video with DINet deformation-inpainting that preserves mouth texture from reference frames. Not for quick CPU jobs, not without OpenFace landmarks, not for commercial delivery without checking rights (no clear permissive license found).
---

# DINet Visual Dubbing

DINet (AAAI 2023, NetEase Fuxi) déforme les traits de 5 images de référence pour repeindre la bouche : il préserve mieux la texture haute résolution que les modèles qui génèrent les pixels depuis un latent.

## Quand l'utiliser

- dubbing a high-resolution face video with DINet deformation-inpainting that preserves mouth texture from reference frames.
- Ne pas l'utiliser : quick CPU jobs, not without OpenFace landmarks, not for commercial delivery without checking rights (no clear permissive license found).

## Licence — à traiter comme non commerciale

- Dépôt officiel MRzzm/DINet : aucun fichier de licence permissive identifié lors de la vérification ; sans licence, le droit par défaut s'applique (pas de réutilisation libre).

- Ne pas l'utiliser pour une livraison commerciale sans accord écrit des auteurs ; le réserver à l'évaluation/recherche personnelle.

- Vérifier à nouveau le dépôt au moment de l'usage : une licence ajoutée changerait ce statut.

## Prérequis réels

- OpenFace pour extraire les landmarks 2D (CSV) de la vidéo source : étape obligatoire et source d'erreurs la plus fréquente.

- Vidéo 25 fps alignée image par image avec le CSV de landmarks ; tout décalage lève « video frames are misaligned with detected landmarks ».

- GPU en pratique (déformation + inpainting haute résolution) ; CPU non réaliste au-delà d'un test très court.

- Poids d'entraînement à placer selon le README du dépôt ; vérifier leur présence avant de déboguer le code.

## Paramètres et entrées réels

- Entrées : vidéo source mp4 (pas la vidéo de tracking produite par OpenFace), audio de conduite wav, CSV de landmarks correspondant exactement à cette vidéo.

- 5 images de référence déformées par frame (architecture du papier) : choisir une source où la bouche prend des formes variées aide la texture.

- Résolution : conçu pour la haute résolution ; en livraison utilisateur, travailler puis livrer en 720p par défaut.

- Ne pas inventer de drapeaux : lire `inference.py --help` / les options du dépôt installé et noter les valeurs utilisées.

## Étapes

1. Convertir la source en 25 fps constant, 720p, sans image dupliquée/supprimée.

2. Extraire les landmarks OpenFace (2D + tracking) sur exactement ce fichier ; contrôler le nombre de lignes CSV = nombre d'images.

3. Test 5 s ; si misalignment, régénérer le CSV plutôt que forcer le code.

4. Lancer la durée complète avec la voix entière ; évaluer texture bouche, dents, bord du masque d'inpainting.

## Limites honnêtes et pièges

- Chaîne fragile : OpenFace, fps, résolution et CSV doivent concorder ; la plupart des échecs rapportés viennent de là, pas du modèle.

- Barbe, bouche peu visible, visage petit ou de profil : qualité en chute.

- Bord de zone inpaintée parfois visible (rectangle) : prévoir un fondu en post-production si besoin.

- Pas de temps réel ; annoncer un délai mesuré, pas estimé au doigt mouillé.

## Critères qualité mesurables

- Texture bouche/dents plus proche de l'original que Wav2Lip sur captures comparées.

- Aucun bord de masque visible à vitesse normale en 720p.

- Bilabiales à ±1 image ; LSE-C/LSE-D en progrès vs source.

- Zéro image perdue/dupliquée : durée et fps sortie = entrée.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **NON FAISABLE production CPU**.
- Haute résolution + OpenFace + déformation/inpainting ; aucun mode CPU officiel ni empreinte mémoire publiée trouvée. DH_live_mini est son dérivé mini 128 / 39 Mflops pensé CPU/web (skill dh-live-mini déjà présente). DINet complet : GPU.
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
