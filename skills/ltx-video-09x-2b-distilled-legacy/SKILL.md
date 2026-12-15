# LTX-Video 0.9.x — l'ancien LTX, muet et léger
## Faits officiels vérifiés le 12 déc. 2026
- Famille d'origine (nov. 2024 → 0.9.8 le 16 juil. 2025) : 2B puis 13B, dev/distilled/mix, variantes FP8 officielles. Dépôt Lightricks/LTX-Video en maintenance, plus de développement actif.
- VIDÉO MUETTE : aucun audio généré en 0.9.x. L'audio synchronisé commence à LTX-2 (annoncé 23 oct. 2025). Toute fiche attribuant le son à LTX-Video 0.9.x confond les générations.
- Distilled 0.9.8 : 13B et 2B distillés du 13B-dev, 8 steps, jusqu'à 60 s annoncées en long-shot 13B ; pour la règle maison, rester sur des clips de 5 s.
- Résolutions multiples de 32, frames 8n+1, meilleur sous 720x1280 et 257 frames (guide officiel) ; défaut historique 1216x704 à 30 fps.
- Vitesse de référence papier : 5 s 768x512 24 fps en ~2 s sur H100 (2B) ; Q8 communautaire : 720x480x121 en moins d'1 min sur RTX 4060 8 Go.
- Poids : fichier 2B distilled ~6,3 Go + encodeur T5-XXL à ajouter ; 13B distilled fp8 ~15,7 Go. Code Apache-2.0, poids LTXV Open Weights License (depuis 0.9.6 ; OpenRAIL-M avant) : commercial gratuit sous 10 M$ de revenus annuels.
- Testé officiel : Python 3.10.5, CUDA 12.2, PyTorch >=2.1.2 ; MPS macOS partiel. Aucun mode CPU officiel utile.
## Verdict machine Muse
- Impossible ici en pratique : 2B distilled 6,3 Go + T5-XXL dépassent la RAM libre (~0,6-2 Go) et aucun GPU pour les kernels FP8 (Ada+). Ne rien télécharger.
## Commandes prêtes PC GPU 8-16 Go VRAM, 32 Go RAM
    git clone https://github.com/Lightricks/LTX-Video.git && cd LTX-Video
    python -m venv env && source env/bin/activate
    python -m pip install -e .[inference]
    python inference.py --prompt "<action>" --conditioning_media_paths depart.png --conditioning_start_frames 0 --height 1280 --width 720 --num_frames 121 --seed 42 --pipeline_config configs/ltxv-2b-0.9.8-distilled.yaml
- ComfyUI recommandé par Lightricks pour la qualité ; vérifier le nom exact du config dans le dépôt cloné.
- Ajouter voix/musique au montage : aucun son ne sort du modèle.
## Quand le choisir
- Brouillons rapides et itérations sur petit GPU ; pour un livrable client 720p en 2026, Wan TI2V-5B (Apache-2.0, 24 Go) ou LTX-2.5 (audio, gros GPU) sont les voies actuelles.
## Sources officielles
- https://github.com/Lightricks/LTX-Video (README lu 12 déc. 2026)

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
