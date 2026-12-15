# Wan 2.2 Animate-14B — transfert de mouvement
## Faits vérifiés le 12 déc. 2026
- Variante spécialisée sortie le 19 sept. 2025, Apache-2.0, dans le dépôt Wan-Video/Wan2.2 (tâche animate-14B).
- Deux modes : animation de personnage (le personnage de l'image rejoue le mouvement de la vidéo de référence) et remplacement de personnage dans une vidéo.
- Entrées : image personnage + vidéo de mouvement ; prétraitement obligatoire (pose, masques) via les scripts du dépôt avant generate.py.
- Sortie 720P (720*1280 / 1280*720), vidéo muette.
- Classe matérielle des 14B : commande officielle mono-GPU 80 Go VRAM ; téléchargement ~72 Go. Aucun mode CPU officiel.
- Consentement : visage/corps d'une vraie personne = accord réel documenté avant génération, surtout en remplacement.
## Verdict machine Muse
- Impossible ici : 0 GPU, 7,8 Go RAM, prétraitement pose/masque en plus. Ne rien télécharger ; pour un présentateur parlant, voir S2V (aussi 80 Go) ou les voies hébergées/motion design.
## Commandes prêtes station GPU (80 Go VRAM, 64 Go RAM, NVMe)
    git clone https://github.com/Wan-Video/Wan2.2.git && cd Wan2.2
    pip install -r requirements.txt
    huggingface-cli download Wan-AI/Wan2.2-Animate-14B --local-dir ./Wan2.2-Animate-14B
    # 1) prétraitement pose/masques selon le README du dépôt (dossier Wan-Animate)
    # 2) génération
    python generate.py --task animate-14B --ckpt_dir ./Wan2.2-Animate-14B --offload_model True --convert_model_dtype
- Suivre les arguments exacts du README de la version clonée : ils évoluent, ne pas recopier un tutoriel daté.
- Tester d'abord 480P/court pour valider pose et identité avant le rendu 720P complet.
## Pièges
- Identité qui dérive sur mouvements rapides ; mains et occlusions fragiles.
- Ce n'est pas du doublage : la bouche ne suit pas une voix off imposée (c'est S2V, autre modèle).
## Sources officielles
- Wan-Video/Wan2.2 GitHub (README famille, tâche animate-14B)
- Carte Wan-AI/Wan2.2-Animate-14B sur Hugging Face (Apache-2.0)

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
