---
name: liveportrait-cpu-force-cpu
description: >-
  LivePortrait en mode CPU officiel (flag_force_cpu) sur petite machine sans GPU : prérequis chiffrés, poids humains ~522 Mo, piège licence InsightFace non commerciale, et limites honnêtes vs FOMM/TPSMM 256. Use when animating a portrait from a driving video on CPU. Not for audio-driven speech (il faut une vidéo de conduite), not for body animation. Personnes réelles : consentement documenté uniquement.
---
# LivePortrait CPU — ce qui est prouvé, ce qui ne l'est pas
## Faits officiels (dépôt KlingAIResearch/LivePortrait, lu 13 déc. 2026)
- Code MIT ; modèles InsightFace bundlés (buffalo_l) non commerciaux recherche seulement : usage commercial = les retirer/remplacer.
- Config d'inférence officielle : `flag_force_cpu` existe (mode CPU prévu par les auteurs), entrée 256x256, sortie 25 fps, stitching/retargeting yeux-lèvres, pasteback.
- ~130M paramètres ; poids humains ~522 Mo fp32 sur disque (F 3,3 + M 108 + G 212 + W 174 + S/R 2,3 Mo) ; pack HF total ~2,14 Go avec animaux/InsightFace : ne télécharger que le sous-ensemble humain.
- Vitesse officielle : 14,77 ms/frame sur RTX 4090 torch.compile. Aucun chiffre CPU officiel publié : ne pas inventer de fps CPU, mesurer sur la machine cible (test 25 frames d'abord).
- Dépendances : torch CPU (~800 Mo), onnxruntime CPU (pas -gpu), opencv, ffmpeg sur le PATH. Budget disque réaliste ~1,5-2 Go venv+poids.
## État sur la machine Muse (13 déc. 2026)
Clone officiel présent sous ~/workspace/tools/lotb-portrait-cpu/LivePortrait (76 Mo avec preuves) mais NON exécuté : le contenu a échoué un contrôle de risque d'exécution, exécution interdite sans accord explicite de l'utilisateur. Ne pas lancer inference.py/app.py depuis ce clone sans cet accord ; ne pas copier ses fichiers ailleurs.
## Recette quand l'exécution est autorisée
1. Consentement documenté (source + conducteur) ou personnage fictif/IA.
2. Venv dédié, torch CPU + onnxruntime CPU, poids humains seuls depuis HF KlingTeam/LivePortrait.
3. Driving 1:1, tête centrée, 1re frame frontale neutre ; source portrait net.
4. Test 1 s / 25 frames chronométré + RSS avant tout clip long ; extrapoler, arrêter si >30x temps réel.
5. Sortie muette : muxer la voix séparément (voir audio-sync-cpu-pipeline-honnete), export 720x1280 sans filigrane.
## Limites
Pas d'audio en entrée : la synchro bouche vient de la performance du conducteur, pas du fichier voix. Corps/épaules peu animés. Détourage/pasteback à contrôler frame par frame.

## Comparaison rapide CPU
- FOMM : 256x256, checkpoint vox ~729 Mo, MIT, qualité 2019, vieux torch.
- TPSMM : 256x256, vox ~351 Mo, MIT, meilleure grande pose que FOMM.
- LivePortrait : coeur 256, pasteback, stitching/retargeting, ~522 Mo humains.
- EDTalk-A : audio direct, 256, pack HF ~1,98 Go, Python 3.8, CPU non documenté.
- AniPortrait : diffusion SD1.5 512, ~10,3 Go de poids, GPU 16-24 Go pratique.
- DreamTalk : checkpoints retirés du public, recherche/non commercial seulement.
- SadTalker : prouvé ici à 1 h 24 pour 11 s, écarté pour la production.

## Préparation des entrées
- Source : portrait net, visage frontal, expression neutre, fond simple.
- Conduite : vidéo 1:1, tête centrée, peu d'épaules, première frame neutre.
- Même personne ou personnage fictif de préférence pour la ressemblance.
- Retirer mains devant le visage, lunettes de soleil, occlusions fortes.
- Durée test : 1 s d'abord, puis 5 s, jamais un épisode d'emblée.

## Mesures obligatoires avant promesse
- Temps par frame et temps total du test, extrapolés au clip complet.
- RSS maximum pendant l'inférence, swap touché ou non.
- Résolution réelle de sortie et qualité du pasteback aux bords.
- Arrêt si le ratio dépasse environ 30x le temps réel.
- Un seul test lourd à la fois sur cette machine partagée.

## Repli classique prouvé ici
- Warping TPS NumPy/OpenCV maison, portrait synthétique dessiné en code.
- 512x512, 50 frames, 25 fps, 583 ms/frame sous charge, 265 Mo RSS.
- Preuve : ~/workspace/tools/lotb-portrait-cpu/proof-tps-opencv-512.mp4
- Cartoon seulement : ne pas le présenter comme photoréaliste ni comme avatar.
