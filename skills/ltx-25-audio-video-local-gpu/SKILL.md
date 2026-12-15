# LTX-2.5 — réel, audio synchronisé, très lourd
## Existence et faits officiels vérifiés le 12 déc. 2026
- LTX-2.5 existe vraiment : sorti le 11 août 2026, recommandé par Lightricks, code dans Lightricks/LTX-2 (GitHub), poids Lightricks/LTX-2.5 (Hugging Face). Ce n'est pas un nom de comparatif.
- Lignée : LTX-Video 0.9.x (2024-2025, vidéo muette) → LTX-2 (annoncé 23 oct. 2025, poids janv. 2026, 19B) → LTX-2.3 (mars 2026, 22B, legacy) → LTX-2.5 (11 août 2026, 22B).
- Audio synchronisé VRAI à partir de LTX-2 : vidéo et son (dialogue, ambiance, effets) générés dans le même processus ; LTX-2.5 ajoute le multi-shot natif (même personnage/voix/lumière entre plans).
- Architecture : DiT 22B + encodeur texte Gemma 4 12B fine-tuné (bundlé, non substituable) + VAE vidéo + VAE audio + upscaler latent.
- Pack de démarrage officiel (distilled) : ~66 GiB de téléchargement ; défaut 1024x1536 à 24 fps, 121 frames ≈ 5 s ; 4K possible (3840x2176). Pour la règle 720p : générer 720x1280, ne pas monter en 4K.
- Poids ouverts mais GATED : compte Hugging Face + acceptation des termes + token Read requis (401/403 sinon). Contraire à la règle « aucun compte » sans accord explicite de l'utilisateur.
- Licence poids : LTX-2.x Community License (pas Apache-2.0 ; seul le code est Apache-2.0). Commercial gratuit sous 10 M$ de revenus annuels, licence payante au-delà ; l'encodeur Gemma garde les conditions Google.
- Quantification officielle : --quantization fp8-cast (bf16 décasté à la volée) ou fp8-scaled-mm sur Hopper+ ; --offload cpu/disk si VRAM limitée. Aucun minimum VRAM grand public publié par Lightricks ; leurs conseils d'attention visent Hopper/Blackwell datacenter.
## Arithmétique matérielle (estimation étiquetée)
- Transformer bf16 ~42-44 Go ; en fp8-cast ~22 Go résidents + activations ; encodeur Gemma 12B bf16 ~26 Go à décharger en RAM.
- PC réaliste : 32 Go VRAM (classe RTX 5090) + 64 Go RAM + NVMe 200 Go libres = plausible lent en distilled fp8 + offload ; 48-80 Go VRAM = confortable. 16-24 Go = non démontré, ne pas promettre.
## Verdict machine Muse
- Impossible ici : 66 GiB de poids, 22B+12B paramètres, 0 GPU, 7,8 Go RAM, et téléchargement gated exigeant un compte. Ne rien installer.
## Commandes prêtes PC GPU (après accord compte HF)
    git clone https://github.com/Lightricks/LTX-2.git && cd LTX-2
    uv sync --extra natten
    hf auth login
    hf download Lightricks/LTX-2.5 diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors vae/ltx-2.5-video-vae-bf16.safetensors vae/ltx-2.5-audio-vae-bf16.safetensors latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors --local-dir models/ltx-2.5
    uv run python -m ltx_pipelines.distilled --transformer-path models/ltx-2.5/diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors --text-encoder-path models/ltx-2.5/text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors --video-vae-path models/ltx-2.5/vae/ltx-2.5-video-vae-bf16.safetensors --audio-vae-path models/ltx-2.5/vae/ltx-2.5-audio-vae-bf16.safetensors --spatial-upsampler-path models/ltx-2.5/latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors --num-frames 121 --seed 42 --output-path output.mp4 --prompt "<paragraphe chronologique, dialogue entre guillemets>" --quantization fp8-cast --offload cpu
- Prompt LTX : un paragraphe, <200 mots, dialogue exact entre guillemets, sons décrits ; vérifier synchro labiale et langue avant livraison, l'audio généré ne remplace pas une voix off imposée (Bella) sans validation.
## Sources officielles
- https://github.com/Lightricks/LTX-2 (README lu 12 déc. 2026 : 66 GiB, licences, fp8/offload)
- https://github.com/Lightricks/LTX-Video (news 11 août 2026 LTX-2.5, lignée)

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
