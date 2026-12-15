# Vidéo IA sur CPU sans GPU : voies réelles et temps chiffrés

## Distinction de départ (à dire avant tout chiffre)
1. Génération vidéo IA (diffusion : SVD, Mochi, Wan, LTX) : invente des frames.
2. Animation par transfert/interpolation (FOMM, RIFE) : déforme ou interpole l'existant.
3. Motion design local (Remotion, HyperFrames, ffmpeg, Blender Cycles) : programmé, net,
   déjà installé et testé sur cette machine — ce n'est pas de la génération IA.
Confondre 2/3 avec 1 fait promettre ce que la machine ne peut pas livrer.

## Ce qui est prouvé impossible ou impraticable ici
- SVD, Mochi, Wan 14B, LTX-2.x, HunyuanVideo, FramePack, CogVideoX : GPU + VRAM exigés
  par leurs docs officielles (registre local §9) ; poids + encodeurs de 4,5 à 43 Go
  à charger alors qu'il reste ~0,8–2 Go de RAM libre mesurée le 12 déc. 2026.
- Aucun benchmark CPU crédible publié pour SVD/Mochi : l'absence de mesure, jointe aux
  temps A100/H100 officiels, vaut preuve d'impraticabilité, pas invitation à tester.

## Voies CPU réelles, avec temps sourcés
| Voie | Nature | Temps sourcé | Limites |
|---|---|---|---|
| AnimateDiff SD1.5 CPU (diffusers, 25 steps) | Génération T2V 512×512 | ~2 min/frame (doc Tenstorrent, CPU non précisé) | 16 f. = ~32 min pour 2 s à 8 fps ; RAM fp32 élevée |
| AnimateDiff-Lightning 4 steps (ByteDance) | Génération T2V distillée | ~20 s/frame CPU (même doc) | 16 f. ≈ 5 min 20 pour 2 s ; qualité SD1.5, boucles courtes |
| FOMM (First Order Motion Model) | Transfert de mouvement image+vidéo pilote | Poids 228 Mo, sortie 256×256, mode CPU officiel | Exige une vidéo pilote ; visage surtout ; pas de prompt |
| RIFE interpolation (llvmpipe CPU, 4 cœurs) | Interpolation, pas génération | ~1,4 s/frame en 540×960 (rife-v4.6) | Artefacts mains/texte ; doubler 5 s ≈ minutes |
| Remotion / HyperFrames (installés) | Motion design programmé | ~85 s pour 3 s / ~1,4 s par frame (mesures locales) | Aucune invention photoréaliste |
| sd.cpp + DreamShaper 8 LCM (installé) | Image fixe CPU | 512×512 en 495 s sous charge, RSS 1,64 Go | Images de départ seulement, pas vidéo |

## Temps par seconde de vidéo (à annoncer tel quel)
- AnimateDiff standard : ~16 min de calcul par seconde de vidéo (8 fps).
- AnimateDiff-Lightning : ~2 min 40 par seconde de vidéo (8 fps), avant upscale 720p.
- Sur 4 cœurs partagés déjà chargés, prévoir plus lent que ces chiffres de référence.
- Un clip pub de 5 s en Lightning ≈ 13–20 min de calcul pour 40 frames à 8 fps,
  puis interpolation RIFE et upscale : faisable en dépannage, pas en production série.

## La seule piste expérimentale non prouvée : Wan 2.1 1.3B GGUF via sd.cpp
- sd.cpp supporte Wan2.1/2.2 en backend CPU et GGUF (README officiel, sept. 2025+).
- Pack minimal : diffusion Q4 0,816 Go + encodeur UMT5-XXL Q2_K 1,86 Go + VAE 0,254 Go
  ≈ 2,93 Go ; pack Q4 encodeur = 4,73 Go. L'encodeur texte domine le budget.
- Aucun temps CPU publié trouvé ; référence GPU RTX PRO 6000 : ~104 s pour 65 frames
  832×480, 20 steps. Extrapolation CPU = heures, étiquetée estimation, pas mesure.
- Verdict : test micro (17 frames, 416×240, steps réduits, mmap, RAM libérée) possible
  un jour de charge faible, avec accord pour télécharger ~3 Go ; jamais promis en prod.

## Recommandation pratique sur cette machine
1. Production quotidienne : clips hébergés gratuits sans filigrane + montage local.
2. Besoin 100 % local : motion design Remotion/HyperFrames/ffmpeg (déjà prouvé).
3. Expérimentation IA locale : AnimateDiff-Lightning petit format, ou FOMM/RIFE ciblés.
4. Ne pas installer SVD/Mochi ici : échec prévisible, saturation des autres travaux.

## Sources (lues le 12 déc. 2026)
- Tenstorrent, AnimateDiff CPU : https://docs.tenstorrent.com/tt-vscode-toolkit/lessons/animatediff-video-generation/
- sd.cpp officiel : https://github.com/leejet/stable-diffusion.cpp
- Packs Wan GGUF : https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF/blob/main/BENCHMARKS.md
- FOMM ONNX 228 Mo : https://huggingface.co/qualcomm/First-Order-Motion-Model
- Registre local §8–§9 : ~/workspace/tools/REGISTRE-OUTILS.md

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
