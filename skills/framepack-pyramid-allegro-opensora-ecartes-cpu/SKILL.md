# Basse VRAM ne veut pas dire CPU : 4 candidats écartés
## FramePack (lllyasviel, avr. 2025)
- Officiel : RTX 30/40/50, fp16/bf16, 6 Go VRAM min pour 1 min 30 fps en 13B.
- Mécanisme : poids streamés depuis RAM système ; RAM 16 Go min, 32 Go+ recommandé (Studio).
- Téléchargement ~42,85 Go ; pack fp8 ComfyUI ~27 Go, fp16 encodeur ~34 Go.
- Code Apache-2.0, poids dérivés HunyuanVideo = licence Tencent Community,
  exclusion UE/UK/Corée du Sud, seuil 100M MAU. Bénin couvert, mais à dire.
- Vitesse GPU : ~1,5-2,5 s/frame RTX 4090 rapporté ; CPU 4 cœurs = sans objet.
## Pyramid Flow (ICLR 2025)
- 384p 5 s / 768p 10 s 24 fps, T2V et I2V, entraîné données ouvertes, 20,7k h A100.
- Officiel : CPU offloading pour <8 Go GPU, sequential offload ~8 Go, standard ~12 Go.
- Fichiers miniFLUX ~34,8 Go ; environnement Python 3.8.10 / PyTorch 2.1.2 daté.
- Licences mixtes : code MIT, miniFLUX Apache-2.0, checkpoint SD3 Stability Community.
- Aucun mode CPU seul documenté ; offload suppose toujours un GPU CUDA.
## Allegro (Rhymes AI, oct. 2024)
- DiT 2,8B + VAE 175M, T2V 720x1280, 88 frames, 6 s, 15 fps, Apache-2.0 code+poids.
- Officiel : 9,3 Go GPU BF16 avec CPU offload, 27,5 Go sans ; CUDA 12.4+, PyTorch 2.4+.
- Pack complet ~41,3 Go malgré petit DiT : encodeurs T5/CLIP dominent.
- Temps rapporté ~20 min par clip 6 s sur 1x H100, ~3 min sur 8x H100.
- Extrapolation CPU honnête : jours par clip, pas une alternative.
## Open-Sora (HPC-AI Tech)
- 1.2 : 1,1B, 144p-720p, 0-16 s, I2V et extension, Apache-2.0, mais rapport officiel :
  inférence exige plus d'un GPU 80 Go avec parallélisme de séquence pour les grands formats.
- 2.0 : 11B, pic 60,3 Go GPU à 768p mono-carte, 44,3 Go sur 4+ cartes H100/H800.
- Petit nombre de paramètres 1.2 trompeur : T5, VAE 3D 384M, activations vidéo.
- Aucun GGUF/ONNX CPU officiel ; projet recherche, pas produit CPU.
## Règle de réfutation en 30 secondes
1. Demander pack complet téléchargé, pas VRAM vitrine.
2. Demander RAM système requise en offload.
3. Demander mode CPU seul documenté oui/non, source officielle.
4. Demander temps par clip sur GPU nommé, puis refuser extrapolation CPU optimiste.
5. Conclure : candidat GPU futur éventuel, pas solution machine actuelle.
## Si un GPU arrive un jour
- 6-8 Go VRAM + 32 Go RAM : FramePack I2V long, Pyramid 384p.
- 12-16 Go VRAM : Allegro offload, Pyramid 768p.
- Open-Sora : seulement intérêt recherche/reproductibilité, dépassé en qualité/VRAM.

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
