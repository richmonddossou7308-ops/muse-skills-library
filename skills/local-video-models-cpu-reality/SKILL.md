# Modèles vidéo locaux : réalité CPU sans GPU
## Verdict pour cette machine (CPU, 7,8 Go RAM, aucun GPU)
- Aucun modèle vidéo de diffusion moderne n'y tourne en pratique : ils exigent un GPU CUDA et de la VRAM.
- Prétendre le contraire fait perdre des heures ; la génération se fait en hébergé, le montage en local.
## Prérequis prouvés par les dépôts officiels (décembre 2026)
- CogVideoX-2B : dès ~4 Go VRAM FP16 (plus petit plancher) ; CogVideoX-5B ~5 Go, 1.5-5B ~7–10 Go.
- FramePack (image-to-video, sections successives) : ~6 Go VRAM minimum, lent, mémoire quasi constante.
- Wan 2.1 T2V-1.3B : ~8,2 Go VRAM, 480p ; Wan 2.2 TI2V-5B : 24 Go officiel (4090), ~8–11 Go via ComfyUI offload/quantifié, 720p.
- Wan 2.2 A14B : 80 Go officiel en commande simple, pics mesurés 41–60 Go ; quantifié GGUF ~13–23 Go selon résolution.
- LTX-Video/LTX-2.x : builds FP8/distillés pour réduire la VRAM ; référence LTX-2.5 ≥32 Go, desktop dès ~9–16 Go selon GPU, audio synchronisé.
- HunyuanVideo-1.5 : 14 Go VRAM avec offload, 121 frames 480/720p ; HunyuanVideo original 45–60 Go.
- Stable Video Diffusion : pensé A100 80 Go à l'origine (~180 s/clip), variantes réduites possibles sur GPU modeste.
- AnimateDiff : écosystème SD1.5, GPU 8–12 Go typique selon modules et résolution.
- Licences : Wan Apache 2.0 ; LTX communauté (gratuit sous seuil de revenus) ; Hunyuan/CogVideoX licences propres à relire.
## Alternatives locales honnêtes sur CPU
1. Image fixe animée : parallaxe/Ken Burns ffmpeg, masques rembg, particules et motion design Remotion/HyperFrames/GSAP.
2. stable-diffusion.cpp + DreamShaper 8 LCM : images 512×512 CPU en minutes, pour images de départ, pas pour vidéo.
3. Blender Cycles CPU : rendus 3D courts image par image, lent mais réel ; Eevee indisponible sans GPU.
4. Manim/GSAP/Three.js : animation programmée nette, idéale schémas et motion design.
## Si un GPU devient disponible
- 8 Go : CogVideoX, FramePack, Wan 5B quantifié. 16 Go : LTX FP8, Hunyuan 1.5. 24 Go : Wan 5B officiel 720p.
- Toujours vérifier licence, poids des modèles et RAM système (offload) avant téléchargement.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Identifier la machine réelle : GPU, VRAM, RAM système, disque libre.
2. Comparer aux prérequis officiels du modèle et de la variante visés.
3. Sur CPU sans GPU, conclure non exécutable et basculer en hébergé.
4. Proposer l'alternative locale honnête : Ken Burns, motion design, 3D CPU lente.
5. Si GPU disponible, choisir le palier VRAM et la quantification adaptés.
6. Relire la licence du modèle avant tout téléchargement de poids.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : comfyui-video-workflow-audit, local-ai-video-gpu-budget, hosted-video-free-chain-watermarkfree.
- Lip-sync, avatar parlant et face swap relèvent des skills de la vague 24 : ne pas les dupliquer ici.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Outil et modèle exacts, palier utilisé (gratuit ou payant) et quota consommé.
- Image de départ ou référence utilisée, avec son nom de fichier versionné.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict : retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
## Sources et vérification
- Prix, quotas, filigranes et prérequis matériels changent vite : relire la page officielle le jour même.
- Dater toute affirmation chiffrée et indiquer où elle a été lue.
- Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.
- En cas de contradiction entre sources, annoncer la fourchette et le test qui tranche.
