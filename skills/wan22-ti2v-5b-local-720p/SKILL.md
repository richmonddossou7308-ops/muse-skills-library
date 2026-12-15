# Wan 2.2 TI2V-5B — le seul Wan 2.2 grand public officiel
## Faits officiels vérifiés le 12 déc. 2026
- Sorti le 28 juil. 2025 (code + poids), licence Apache-2.0 code et poids, aucun droit revendiqué sur les sorties (carte Wan-AI/Wan2.2-TI2V-5B).
- Modèle dense 5B, T2V et I2V dans un seul modèle, VAE Wan2.2 compression 16x16x4.
- 720P à 24 fps, tailles exactes 1280*704 ou 704*1280 (pas 1280*720), clip de référence 5 s.
- Commande officielle mono-GPU : au moins 24 Go VRAM (ex. RTX 4090) avec --offload_model True --convert_model_dtype --t5_cpu ; retirer ces flags seulement à 80 Go VRAM.
- Temps officiel : 5 s 720P en moins de 9 min sur un GPU grand public, sans optimisation spécifique.
- Téléchargement officiel ~34,2 Go (diffusion fp32 ~20 Go + encodeur UMT5-XXL ~11,4 Go + VAE ~2,8 Go) : prévoir 50 Go disque libres avec cache.
- Aucun mode CPU officiel : --t5_cpu ne décharge que l'encodeur texte, la diffusion reste GPU. Aucun audio généré : vidéo muette, voix ajoutée au montage.
## Verdict machine Muse (4 cœurs, 7,8 Go RAM, aucun GPU)
- Impossible ici : 24 Go VRAM exigés contre 0 GPU ; même le pack GGUF communautaire le plus léger (diffusion Q2_K ~1,85 Go + UMT5 quantifié ~1,9 Go + VAE 2,82 Go ≈ 6,5 Go) dépasse la RAM libre mesurée (~0,6-2 Go) et le budget 5 Go, avant activations. Ne rien télécharger ici.
## Commandes prêtes PC GPU (24 Go VRAM, 32 Go RAM conseillés)
    git clone https://github.com/Wan-Video/Wan2.2.git && cd Wan2.2
    pip install -r requirements.txt   # torch >= 2.4.0, CUDA
    huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
    python generate.py --task ti2v-5B --size 704*1280 --ckpt_dir ./Wan2.2-TI2V-5B --offload_model True --convert_model_dtype --t5_cpu --image depart.png --prompt "<action unique, mouvement caméra, lumière>"
- Sans --image = text-to-video. Vertical 704*1280 puis upscale léger 720x1280 au montage si le livrable exige 720 exact, en le disant.
- ComfyUI communautaire : diffusion fp16 10 Go, offload natif annoncé dès 8 Go VRAM (doc ComfyUI, pas Alibaba) — plus lent, à tester sur la carte réelle avant promesse.
## Sources officielles
- https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B (carte modèle, lue 12 déc. 2026)
- Dépôt code : Wan-Video/Wan2.2 sur GitHub (README, mêmes chiffres)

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
