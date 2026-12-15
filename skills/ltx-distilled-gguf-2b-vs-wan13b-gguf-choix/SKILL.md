# LTX 2B distilled GGUF vs Wan2.1 1.3B GGUF
## Poids diffusion seuls (trompeurs)
- LTX 0.9.6 distilled Q4_K_M : 1,32 Go ; Q3_K_M 1,01 ; Q8_0 2,02 ; BF16 3,67 (city96/calcuis).
- Wan2.1 1.3B Q4_K_S sd.cpp : 0,816 Go ; Q8_0 1,519 Go (off-grid-ai).
## Pack complet réel
| Poste | LTX 2B distilled | Wan2.1 1.3B |
|---|---|---|
| Diffusion Q4 | 1,32 Go | 0,816 Go |
| Encodeur texte | T5-XXL Q4 ~2,56 Go | UMT5-XXL Q4_K_M 3,66 Go |
| VAE | ~0,3-0,5 Go selon build | 0,254 Go |
| Pack | ~4,2 Go | 4,73 Go |
| Encodeur Q2 extrême | qualité texte dégradée | pack 2,93 Go registre |
- Dans les deux cas pack > RAM libre mesurée 0,6-2 Go sous charge sur cette machine.
- Table embeddings UMT5 déquantifiée fp32 ~4,2 Go si runtime la matérialise (registre).
## Capacités
- LTX 2B : T2V/I2V muet, rapide sur GPU, distilled peu de steps, 1216x704 natif GPU,
  plancher communautaire ~6 Go VRAM GGUF+T5 quantifié, ~10 Go fp8+offload diffusers.
- Wan2.1 1.3B : T2V seul (I2V = 14B), 480p, 81 frames max, mouvement souvent meilleur,
  bench sd.cpp RTX PRO 6000 : 832x480 65 f. 20 steps Q4 optimisé 104 s total GPU.
- Aucun des deux n'a de bench CPU officiel ; sd.cpp backend CPU existe pour Wan,
  ComfyUI-GGUF suppose GPU pour LTX en pratique.
## Licences
- Wan2.1 : Apache-2.0 code et poids, sorties libres, le plus propre commercialement.
- LTX 0.9.x : LTX Open Weights / OpenRAIL-M selon version, restrictions à relire,
  jamais Apache pour les poids ; quantification ne change pas la licence.
## Choix si machine GPU modeste future
1. I2V fidèle 8 Go VRAM : LTX 2B distilled GGUF.
2. T2V licence propre 8 Go VRAM : Wan2.1 1.3B GGUF, encodeur offload RAM 24-32 Go.
3. Audio sync : ni l'un ni l'autre, LTX-2.5/H3 hébergés.
4. CPU actuel : aucun, ne pas télécharger 4+ Go pour un test voué OOM/heures.
## Test micro seulement si accord et machine libre
- 416x240, 17 frames, steps réduits, mmap, vae-tiling, threads 4, RAM libre mesurée avant.
- Arrêt immédiat si swap, OOM ou >30 min sans frame ; consigner comme preuve, pas échec honteux.
- Ne jamais lancer pendant chantier client sur VM partagée.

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
