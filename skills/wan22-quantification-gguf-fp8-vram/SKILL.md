# Wan 2.2 quantifié — ce que GGUF/FP8 change vraiment
## Principe vérifié le 12 déc. 2026
- Alibaba ne publie ni GGUF ni FP8 officiel pour Wan 2.2 : toute quantification est communautaire (ComfyUI, ComfyUI-GGUF, sd.cpp), licence Apache-2.0 héritée des poids, qualité à revalider par clip test.
- Quantifier la diffusion ne suffit pas : l'encodeur UMT5-XXL (11,4 Go bf16, ~6,7 Go fp8, ~3,7 Go GGUF Q4) et le VAE (2,82 Go pour TI2V-5B, ~0,25 Go A14B) s'ajoutent, en VRAM ou en RAM système via offload.
## Tailles diffusion communautaires (fichiers HF, déc. 2026)
| Modèle | fp16/bf16 | fp8 | GGUF Q8_0 | GGUF Q4_K_M | GGUF Q2_K |
|---|---|---|---|---|---|
| TI2V-5B | 10,0 Go | ~5 Go | 5,4 Go | 3,43 Go | 1,85 Go |
| A14B par expert (x2 à télécharger) | 28,6 Go | 14,29 Go | ~15,4 Go | ~9,65 Go | ~5,3 Go |
## Paliers VRAM réalistes (estimations étiquetées, pas des chiffres Alibaba)
- TI2V-5B ComfyUI offload natif : dès 8 Go VRAM selon doc ComfyUI, lent ; 12-16 Go confortable en fp8/GGUF Q4-Q8 ; 24 Go = palier officiel script Alibaba.
- A14B fp8/GGUF : un expert en VRAM, l'autre en RAM ; 24 Go VRAM + 64 Go RAM = possible lent, 32 Go plus sain, 48 Go confortable 720P. Aucun minimum officiel ComfyUI publié pour le 14B.
- Q2_K/Q3 : dégradation visible (détails, texte, mains) ; réserver aux brouillons, livrer en Q4_K_M minimum, Q8 si la carte suit.
## CPU seul : verdict chiffré
- sd.cpp supporte Wan2.2 GGUF en CPU en théorie, mais pack complet TI2V-5B le plus léger ≈ 1,85 + 1,9 (UMT5 Q2) + 2,82 (VAE) ≈ 6,5 Go, au-delà des ~0,6-2 Go RAM libres de la machine Muse et du budget 5 Go, pour des heures par clip de 5 s sur 4 cœurs partagés. Aucun benchmark CPU crédible publié. Ne pas installer ici.
- Sur PC CPU moderne 16 cœurs + 64 Go RAM : expérimentation possible en 480P court, jamais une voie de production 720P.
## Recette PC GPU modeste (12-16 Go VRAM, 32-64 Go RAM)
    # ComfyUI + nœuds GGUF, modèle TI2V-5B Q4_K_M ou Q8_0, UMT5-XXL fp8/GGUF, VAE Wan2.2
    # 704*1280, 121 frames (5 s à 24 fps), offload activé, un seul clip à la fois
- Mesurer temps et pic VRAM du premier clip avant d'enchaîner une série ; noter seed, quant et steps.
## Sources
- Cartes HF officielles Wan-AI (poids de référence) ; fichiers GGUF communautaires cités par taille uniquement
- Doc ComfyUI Wan 2.2 (8 Go TI2V-5B offload) ; skill video-locale-sdcpp-gguf-video pour sd.cpp

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré ; un outil gratuit filigrané est écarté.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine Muse de référence : 4 cœurs partagés, 7,8 Go RAM (~0,6-2 Go libres mesurés), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » ni « coût nul » : licence gratuite, mais GPU, électricité et minutes de calcul restent à charge.

## Procédure de validation avant livraison
1. Écrire le livrable en une phrase : sujet, action unique, durée 5 s, format vertical 720p.
2. Vérifier la machine réelle visée : VRAM, RAM système, disque libre, version CUDA/PyTorch.
3. Relire la licence du checkpoint exact et noter sa date dans le dossier projet.
4. Télécharger depuis la source officielle uniquement, vérifier la taille du pack avant lancement.
5. Générer un clip test court avec seed fixe et prompt noté, jamais une série d'emblée.
6. Mesurer temps réel, pic VRAM et RAM du clip test ; extrapoler la série avec ces chiffres.
7. Contrôler image par image : identité, mains, texte parasite, filigrane, débordement.
8. Contrôler l'audio s'il existe : langue, synchro, niveau ; sinon ajouter la voix au montage.
9. Comparer au brief : produit entier visible, action lisible sans le son, sous-titres au montage.
10. Si le clip échoue deux fois au même endroit, changer d'angle ou de modèle, pas seulement de seed.
11. Exporter en 720p H.264, vérifier durée et résolution avec ffprobe avant envoi.
12. Archiver prompt, seed, modèle, quantification et temps de calcul avec le fichier livré.
13. Annoncer honnêtement ce qui est natif, upscalé, quantifié ou hébergé dans le compte rendu.
14. Ne jamais promettre un délai de série sans le temps mesuré du clip test.
15. En cas d'OOM : réduire résolution ou frames, activer offload, puis seulement changer de quantification.
16. Garder un plan B motion design local si le GPU ou le quota tombe pendant la production.
17. Noter la version exacte du dépôt cloné (commit) pour reproduire le résultat.
18. Séparer poids, cache et sorties sur le disque pour ne pas saturer le système.
19. Tester la lecture du fichier final sur téléphone avant de le déclarer livrable.
20. Si un chiffre matériel vient d'un comparatif, le revérifier sur la source officielle.
21. Conserver les clips ratés utiles comme contre-exemples de prompt, pas comme livrables.
22. Clore par un compte rendu chiffré : modèle, licence, temps, résolution, réserves.
