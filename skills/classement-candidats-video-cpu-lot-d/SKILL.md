# Classement candidats vidéo CPU (lot D, 13 déc. 2026)
## Verdict en une phrase
Sur 4 cœurs / 7,8 Go / aucun GPU, seuls AnimateDiff-Lightning SD1.5 (génération),
RIFE (interpolation) et FOMM/LivePortrait (transfert portrait) sont des voies CPU
réelles ; tout DiT vidéo moderne quantifié reste GPU en pratique, même en GGUF Q4.
## Tableau de décision (pack complet, pas vitrine)
| Candidat | Fonction | Pack quantifié complet | Licence | CPU documenté | Verdict ici |
|---|---|---|---|---|---|
| AnimateDiff-Lightning 4-step | T2V SD1.5 16 f. | module 0,909 Go + base SD1.5 2-4 Go | OpenRAIL-M | oui via diffusers/sd.cpp | seul T2V CPU, ~2 min 40/s vidéo 8 fps sourcé registre |
| RIFE 4.25/4.26 | interpolation x2/x4 | 11-21 Mo ONNX | MIT | oui ONNX CPU | oui, ~1,4 s/frame 540x960 mesuré registre |
| LivePortrait | portrait piloté vidéo | base ~0,52 Go fp32, repo 2,14 Go | MIT code, InsightFace non commercial | partiel, CUDA pensé | test CPU possible 256x256, lent, licence détection à traiter |
| FOMM | transfert mouvement | 228 Mo, 256x256 | MIT-ish à relire | oui officiel | oui petit, qualité datée |
| Wan2.1 T2V-1.3B GGUF Q4 sd.cpp | T2V 480p | 0,816 + UMT5 Q4 3,66 + VAE 0,254 = 4,73 Go | Apache-2.0 | backend CPU sd.cpp oui | non pratique : RAM libre insuffisante, heures/clip estimées, aucun bench CPU officiel |
| LTX-Video 2B 0.9.6 distilled GGUF Q4 | T2V/I2V muet | diffusion 1,32 + T5 Q4 ~2,56 + VAE = ~4,2 Go | LTX Open Weights | ComfyUI-GGUF GPU pensé | non pratique ici, ~6 Go VRAM plancher communautaire |
| FastWan2.2 TI2V-5B 3-step GGUF | TI2V 720p | Q6 4,14 + UMT5 3,66 + VAE 1,41 = ~9,2 Go | Apache-2.0 base | sd.cpp CPU théorique | non, > RAM totale en pack |
| FramePack 13B | I2V long | 42,85 Go téléchargement, fp8 ~27 Go | Apache code, poids Hunyuan Tencent | non, RTX 30/40/50 6 Go VRAM min | non malgré 6 Go VRAM : RAM système 16-32 Go requise |
| Pyramid Flow 384p/768p | T2V/I2V 5-10 s | miniFLUX ~34,8 Go fichiers | MIT code, Apache miniFLUX, SD3 Community | non, <8 Go VRAM offload | non |
| Allegro 2.8B | T2V 720x1280 6 s 15 fps | pack 41,3 Go, plus gros fichier 8,9 Go | Apache-2.0 | non, CUDA, 9,3 Go VRAM offload / 27,5 sans | non, ~20 min/6 s sur H100 sourcé |
| Open-Sora 1.2 1.1B / 2.0 11B | T2V/I2V | 1.2 petit mais T5+VAE lourds ; 2.0 pic 60,3 Go GPU 768p | Apache-2.0 | non | non, inférence multi-GPU documentée 1.2 |
| SVD quantifié | I2V | aucun GGUF/ONNX CPU officiel | Community | non | non, registre §11 |
| CogVideoX EN LIGNE uniquement (précision utilisateur 13 déc.) | T2V/I2V hébergé | aucun poids local, jamais candidat CPU | 2B Apache, 5B licence custom | sans objet | route hébergée réutilisable, voir cogvideox-en-ligne |
## Règle de classement par fonction
1. T2V inventé local obligatoire : AnimateDiff-Lightning basse résolution, sinon hébergé.
2. I2V produit/personnage fidèle : hébergé Flow/Vids/LoreMotion, local = Ken Burns/parallaxe.
3. Audio synchronisé natif : aucun CPU local ; LTX-2.5/MiniMax H3 hébergés ou voix off séparée.
4. Portrait qui parle : DH_live_mini/Wav2Lip déjà traités, LivePortrait si vidéo pilote, sinon hébergé.
5. Interpolation/fluidité : RIFE ONNX CPU, c'est le meilleur rapport coût/résultat local.
6. Pub motion design : Remotion/HyperFrames local d'abord, génération IA seulement pour plans héros.
## Pièges de classement
- 6 Go VRAM ne veut pas dire CPU : FramePack streame 13B depuis 16-32 Go de RAM système.
- GGUF Q4 de diffusion ne suffit pas : UMT5/T5-XXL quantifié domine le pack Wan/LTX.
- Distillé 3-4 steps réduit les steps, pas la taille des activations ni de l'encodeur.
- Licence code Apache ne couvre pas toujours les poids (FramePack/Hunyuan, LTX).
## Déroulé
1. Écrire fonction, durée, résolution, deadline, fidélité visage/produit exigée.
2. Éliminer tout candidat dont pack complet > RAM libre mesurée le jour même.
3. Éliminer tout candidat sans mode CPU documenté si deadline < 24 h.
4. Choisir voie locale réelle ou bascule hébergée, annoncer temps par seconde.
5. Test unitaire chronométré avant série, frames inspectées.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté, on passe au suivant.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Voix off gardée entière, jamais découpée mot à mot pour forcer la synchro.
- Aucun paiement, compte ou clé sans accord explicite ; quotas annoncés honnêtement.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM, aucun GPU, RAM libre souvent 0,6-2 Go sous charge.
## Critères d'acceptation
- Frames extraites et inspectées (visage, mains, texte, coins filigrane), pas un verdict sur vignette.
- Durée, résolution, fps, poids fichier et loudness mesurés par ffprobe avant annonce.
- Limite réelle dite avant livraison : natif ou upscalé, mesuré ou estimé, quota consommé.
- Journal reproductible : modèle, quantification, seed, prompt, temps, verdict par clip.
## Journal à tenir
- Date, projet, plan, fonction demandée (T2V/I2V/audio/portrait/interpolation/pub) en une ligne.
- Outil exact, palier, quota consommé, image de départ versionnée.
- Temps de calcul réel et RAM pic si mesurables, échecs et motif exact.
- Fichier livré : nom, durée, résolution, poids, loudness.
## Sources et vérification
- Relire la source officielle le jour même : licence, poids, prérequis, quota changent vite.
- Dater tout chiffre et dire où il a été lu ; ne jamais transformer un blog en promesse.
- Pack complet toujours : diffusion + encodeur texte + VAE + activations, pas le seul GGUF vitrine.
- En cas de contradiction, annoncer la fourchette et le test qui tranche.
