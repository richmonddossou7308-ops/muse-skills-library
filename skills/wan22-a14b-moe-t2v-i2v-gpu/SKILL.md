# Wan 2.2 A14B — MoE 27B total, 14B actifs
## Faits officiels vérifiés le 12 déc. 2026
- T2V-A14B et I2V-A14B sortis le 28 juil. 2025, Apache-2.0 code et poids.
- Architecture MoE deux experts (high-noise puis low-noise), ~14B chacun, 27B total, 14B actifs par step : télécharger les DEUX experts, un seul actif à la fois.
- Résolutions 480P et 720P (1280*720 / 720*1280 / 832*480 / 480*832), clips ~5 s, vidéo muette.
- Commande officielle mono-GPU : au moins 80 Go VRAM avec --offload_model True --convert_model_dtype ; sinon multi-GPU FSDP + Ulysses (torchrun --nproc_per_node=8).
- Téléchargement ~126 Go par variante (poids fp32 + UMT5-XXL) : disque NVMe 250 Go libres conseillés si T2V+I2V.
- Aucun temps officiel par clip publié pour l'A14B dans le README (tableau d'efficacité en image) : ne pas inventer de minutes, mesurer sur la carte cible.
- Aucun mode CPU officiel, aucune quantification officielle Alibaba : fp8/GGUF = communautaire (voir skill quantification).
## Verdict machine Muse
- Impossible ici : 80 Go VRAM officiels contre 0 GPU, 126 Go de poids contre ~110 Go disque libres et 7,8 Go RAM. Ne rien télécharger.
## Commandes prêtes PC/station GPU (80 Go VRAM ou multi-GPU)
    git clone https://github.com/Wan-Video/Wan2.2.git && cd Wan2.2
    pip install -r requirements.txt
    huggingface-cli download Wan-AI/Wan2.2-I2V-A14B --local-dir ./Wan2.2-I2V-A14B
    python generate.py --task i2v-A14B --size 720*1280 --ckpt_dir ./Wan2.2-I2V-A14B --offload_model True --convert_model_dtype --image depart.png --prompt "<action>"
- Remplacer i2v-A14B par t2v-A14B et retirer --image pour le texte-vers-vidéo.
- Sur carte 24-32 Go : ne pas lancer le script officiel ; passer par ComfyUI fp8/GGUF avec échange d'experts et RAM système 64 Go, en annonçant lenteur et qualité réduite.
## Choix honnête
- Qualité maximale ouverte Apache-2.0 si le GPU suit ; sinon TI2V-5B (24 Go) ou hébergé gratuit sans filigrane.
- « Meilleur open source global » : affirmation marketing du vendeur (Wan-Bench 2.0 maison), pas un classement indépendant ; Wan 2.5+ sont fermés/API, l'ouvert s'arrête à 2.2.
## Sources officielles
- https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B (README famille : MoE, dates, licence)
- Wan-Video/Wan2.2 GitHub, cartes Wan-AI/Wan2.2-T2V-A14B et Wan-AI/Wan2.2-I2V-A14B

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
