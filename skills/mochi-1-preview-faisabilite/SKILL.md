# Mochi 1 Preview — faisabilité et verdict matériel

## Ce que c'est, chiffres officiels
- Modèle text-to-video de Genmo, checkpoint unique public `genmo/mochi-1-preview` (recherche, oct. 2024).
- DiT AsymmDiT : 10 milliards de paramètres, 48 couches, 24 têtes, flux visuel 3072, flux texte 1536.
- VAE AsymmVAE : 362M paramètres, compression 8x8 spatiale et 6x temporelle, latent 12 canaux.
- Encodeur de prompt : un seul T5-XXL.
- Sortie native : 480p (848x480), 30 fps, jusqu'à 163 frames soit environ 5,4 s.
- Pas d'image-to-video officiel dans ce checkpoint : entrée texte uniquement.
- Mochi 1 HD 720p annoncé n'a pas été publié dans les sources officielles vérifiées le 12 déc. 2026.

## Licence
- Apache-2.0 sur la model card Hugging Face (`license: apache-2.0`) et dans le README officiel.
- Usage personnel et commercial permis par Apache-2.0, avec conservation des notices.
- Aucun compte ni gated access constaté sur les poids publics ; ne créer aucun compte sans demande.

## Exigences officielles, par chemin
- Implémentation Genmo d'origine : environ 60 Go VRAM sur un seul GPU, au moins 1 H100 recommandé, multi-GPU possible en découpant le modèle.
- Ancien README Hugging Face : au moins 4 H100 — chiffre historique, remplacé par le README actuel à 60 Go / 1 H100.
- Diffusers pleine précision : au moins 42 Go VRAM.
- Diffusers variante bf16 : environ 22 Go VRAM, légère perte de qualité.
- Décodage pleine précision de 163 frames : au moins 70 Go VRAM selon la doc Diffusers.
- ComfyUI optimisé : moins de 20 Go VRAM selon Genmo ; en pratique viser 24 Go pour la marge VAE.
- Aucun mode CPU officiel documenté. `--cpu_offload` décharge vers RAM mais exige toujours un GPU CUDA.
- Poids : dit.safetensors environ 40,1 Go en pleine précision ; ensemble Diffusers environ 51,5 Go ; variante bf16 complète environ 40 Go.

## Verdict machine Muse (12 déc. 2026)
- Machine : 4 coeurs partagés, 7,8 Go RAM totale, environ 0,7 à 2 Go libres, aucun GPU, environ 110 Go disque.
- Même la plus petite variante communautaire GGUF complète pèse 7,67 Go de poids, avant activations.
- Elle dépasse donc la RAM libre et n'a aucun GPU où s'exécuter.
- Conclusion prouvée : inférence Mochi impossible ici, ni officielle, ni FP8, ni GGUF, ni CPU.
- Ne télécharger aucun poids sur cette machine ; ne pas installer torch pour Mochi.

## Correction gratuit illimité
- Gratuit veut dire : poids et code Apache-2.0, pas d'abonnement, pas de filigrane imposé.
- Illimité est faux en pratique : chaque clip coûte du temps GPU, de l'électricité et de la VRAM.
- Sur H100 ou RTX 4090 loué, le coût est celui de la location, pas zéro.
- Le playground hébergé Genmo a ses propres limites et conditions ; ce n'est pas le local illimité.

## PC réel requis
- Confortable : RTX 4090/3090 24 Go VRAM, 32 à 64 Go RAM, 50 Go disque libre, ComfyUI FP8 ou Diffusers bf16.
- Officiel Genmo : H100 80 Go, ou A100 80 Go, RAM 64 Go et plus.
- Limite basse communautaire : 12 à 16 Go VRAM en GGUF Q4/Q8 avec offload, lent, qualité réduite, 32 Go RAM.
- En dessous de 12 Go VRAM ou sans GPU : ne pas promettre de génération locale.

## Règles utilisateur à appliquer si un GPU devient disponible
- Livrable final 720p : générer en 480p natif puis upscaler proprement vers 720x1280 ou 1280x720 selon format demandé, jamais annoncer du 720p natif.
- Aucun filigrane : le local Apache-2.0 n'en impose pas ; vérifier chaque export.
- Clips courts d'environ 5 s compatibles avec les montages image-to-video habituels, mais Mochi part du texte, pas d'une image de départ.

## Sources officielles
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/mochi
- Dépôt code cité par le README : genmoai/models, renommé genmoai/mochi selon les guides récents ; clone git bloqué par demande d'authentification le 12 déc. 2026, donc code non installé localement.

## Méthode de décision en 5 contrôles
- Contrôle 1 : nvidia-smi affiche-t-il un GPU et combien de VRAM libre.
- Contrôle 2 : RAM totale et libre, pas seulement la fiche commerciale.
- Contrôle 3 : disque libre face aux 16 à 51 Go selon le chemin choisi.
- Contrôle 4 : résolution native acceptée, 480p puis upscale, pas 720p natif.
- Contrôle 5 : entrée texte acceptée, aucune image de départ imposée.
- Un seul contrôle rouge suffit à refuser l'installation locale.
- Documenter les cinq chiffres dans le rapport avant de promettre un clip.
- Revérifier la model card à chaque nouvelle annonce Genmo.
