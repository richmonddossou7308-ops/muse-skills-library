---
name: face-restoration-lipsync
description: >-
  Use when choosing between GFPGAN and CodeFormer to restore a lip-synced face and tuning fidelity versus sharpness. Not for commercial CodeFormer use (S-Lab non-commercial), not when restoration would change identity, not as a substitute for a better lip-sync model.
---

# Face Restoration for Lip-Sync (GFPGAN/CodeFormer)

GFPGAN et CodeFormer réparent le flou du bas du visage après lip-sync, avec des licences et des contrôles très différents. Le choix se fait sur licence, identité et flicker, pas sur la seule netteté.

## Quand l'utiliser

- choosing between GFPGAN and CodeFormer to restore a lip-synced face and tuning fidelity versus sharpness.
- Ne pas l'utiliser : commercial CodeFormer use (S-Lab non-commercial), not when restoration would change identity, not as a substitute for a better lip-sync model.

## Licences comparées — vérifiées

- **GFPGAN** : Apache-2.0 code, excepté composants tiers listés (StyleGAN2 NVIDIA non commercial recherche/évaluation, DFDNet CC BY-NC-SA 4.0, facexlib MIT) ; lire le LICENSE complet.

- **CodeFormer** : **NTU S-Lab License 1.0, non commerciale** ; redistribution et usage selon cette licence, contact auteurs pour le commercial.

- Si le lip-sync amont est Wav2Lip/VideoReTalking/Diff2Lip, le pipeline entier reste non commercial quel que soit le restaurateur.

## Paramètres réels

- GFPGAN : `inference_gfpgan.py -i <entrée> -o <sortie> -v 1.3 -s 2` ; versions 1/1.2/1.3 documentées (1.4 dans le script), `-s` upscale défaut 2, `--only_center_face`, `--bg_upsampler realesrgan` par défaut.

- Versions GFPGAN selon README : 1.2 plus nette mais effet maquillage, 1.3 plus naturelle mais moins nette et identité légèrement changée, 1.4 plus de détail et meilleure identité que 1.3.

- CodeFormer : `inference_codeformer.py -w 0.7 --input_path <entrée>` ; **w dans [0,1]**, petit w = qualité perçue, grand w = fidélité à l'entrée ; `--has_aligned` pour visages déjà croppés/alignés 512×512.

- CodeFormer vidéo documenté : `--bg_upsampler realesrgan --face_upsample -w 1.0 --input_path <vidéo>`.

- Prérequis CodeFormer : PyTorch ≥1.7.1, CUDA ≥10.1 ; GFPGAN : Python ≥3.7, PyTorch ≥1.7, GPU optionnel selon README.

## Méthode de choix

1. Licence d'abord : commercial → écarter CodeFormer et tout amont non commercial.

2. Tester sur 10 frames : GFPGAN 1.3/1.4 vs CodeFormer w=0.5 / 0.7 / 1.0 ; comparer dents, yeux, identité.

3. Préférer la fidélité (w élevé, version naturelle) dès que la personne est réelle et reconnaissable.

4. Envisager masque bas-du-visage fondu pour ne restaurer que la zone floue et garder les yeux originaux.

5. Contrôler le flicker en vidéo, pas seulement les captures.

## Limites honnêtes et pièges

- Détail inventé : dents, pores et reflets restaurés sont plausibles, pas vrais.

- Restauration frame par frame = scintillement possible ; aucun des deux ne garantit la cohérence temporelle.

- Fond upscalé par Real-ESRGAN peut changer le décor : désactiver si seul le visage doit bouger.

- Sur-restaurer un personnage animé/3D le rend « humain » et casse le style.

## Critères mesurables

- Identité préservée par tiers connaissant la personne ; dents séparées sans fusion.

- Flicker absent à vitesse normale ; synchro et durée inchangées.

- Licence du pipeline complet écrite dans le rapport de livraison.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **CPU LENT, sélectif seulement**.
- GFPGAN/CodeFormer 512×512 par frame sur 4 cœurs : mesurer sur 10 frames, restaurer seulement la zone nécessaire, batch 1. CodeFormer non commercial. RAM : garder un seul restaurateur chargé à la fois sous ~2,1 Go dispo.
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
