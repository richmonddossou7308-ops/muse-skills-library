---
name: lip-sync-cpu-quantization
description: >-
  Use when running classic lip-sync on a CPU-only VM and deciding batch sizes, resolution, ONNX export or INT8 quantization feasibility. Not for diffusion models expecting real-time CPU, not for quantization without parity and quality re-checks.
---

# Lip-Sync CPU Optimization and Quantization

Faisabilité VM sans GPU : Wav2Lip passe lentement, la diffusion non. Quantifier aide parfois, dégrade parfois ; mesurer avant de promettre.

## Quand l'utiliser

- running classic lip-sync on a CPU-only VM and deciding batch sizes, resolution, ONNX export or INT8 quantization feasibility.
- Ne pas l'utiliser : diffusion models expecting real-time CPU, not for quantization without parity and quality re-checks.

## Ordres de grandeur honnêtes

- Wav2Lip patch 96×96 : le plus faisable en CPU ; le coût dominant devient souvent détection de visage + restauration éventuelle.

- VideoReTalking (3 réseaux), DINet haute résolution, IP-LAP, Diff2Lip diffusion : GPU en pratique ; CPU = test court, pas production.

- GFPGAN/CodeFormer 512×512 par frame : coûteux en CPU sur 25 fps ; envisager restauration sélective (zone bouche) ou aucune.

- Toujours mesurer : chronométrer 5 s représentatives, extrapoler linéairement, annoncer le délai avant lancement.

## Leviers sans quantization

- Réduire `--wav2lip_batch_size` et `--face_det_batch_size` pour tenir en RAM ; batch plus grand n'accélère pas forcément un CPU saturé.

- Travailler en 720p (règle utilisateur) plutôt que 1080p ; `--resize_factor` si la source est plus grande.

- Limiter les threads aux cœurs réels de la VM pour éviter la contention ; fermer les autres traitements lourds.

- Traiter par segments de parole et réutiliser les frames silencieuses inchangées quand c'est propre.

- Extraire les frames en JPG qualité haute plutôt que PNG si le disque/IO est le goulot, en assumant la légère perte.

## ONNX et quantization INT8

- Export ONNX depuis PyTorch avec axes dynamiques déclarés (batch), sinon le graphe fige la taille d'exemple.

- Quantization dynamique INT8 (ONNX Runtime `quantize_dynamic`) : poids réduits ~4×, gain CPU variable selon instructions disponibles (VNNI) ; peut aussi ralentir sans le bon matériel.

- Les opérations non supportées en INT8 sont sautées silencieusement : vérifier que le modèle est réellement quantifié, pas seulement renommé.

- Parité obligatoire : comparer sorties FP32 vs INT8 sur mêmes frames (écart visuel bouche/dents) et re-mesurer LSE ; une bouche dégradée annule le gain de vitesse.

- Ne quantifier que des poids dont la licence autorise l'usage visé ; la quantization ne change pas la licence non commerciale.

## Pièges

- Promettre un délai sans mesure sur la vraie VM et le vrai plan.

- Swap/RAM saturée : la VM partagée ralentit tout ; surveiller mémoire pendant le test.

- Quantizer puis restaurer fort pour compenser : double dégradation, identité en danger.

## Critères mesurables

- Temps mesuré par seconde de vidéo et délai total annoncé avant production.

- Qualité INT8 vs FP32 comparée sur captures et LSE ; écart rapporté, pas caché.

- RAM pic tenue sans swap massif ; sortie 720p sans filigrane, voix entière.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **Levier, pas miracle**.
- Comparer DH_live_mini déjà présent (39 Mflops/frame, visage 128, MIT, CPU ajouté 2025-03-11, ressources web ~3 Mo) et Ultralight déjà présent (1100 Mflops, visage 160, entraînement GPU par personne, licence floue) avant de quantifier un gros modèle. MuseTalk supérieur mais checkpoint 3,4 Go > RAM dispo. Duix-Avatar écarté : GPU NVIDIA obligatoire, RTX 4070/32 Go RAM recommandés.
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
