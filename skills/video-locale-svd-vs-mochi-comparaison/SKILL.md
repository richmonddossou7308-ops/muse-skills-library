# SVD vs Mochi en local : comparaison honnête

## Verdict court (12 déc. 2026, machine CPU sans GPU)
- Ni SVD ni Mochi ne tournent en pratique sur 4 cœurs partagés + 7,8 Go RAM sans GPU.
- Ce ne sont pas deux alternatives équivalentes : SVD = image-to-video court (2023),
  Mochi = text-to-video 10B (2024). Les comparer sans la tâche visée induit en erreur.
- Pour un futur PC GPU, les deux sont dépassés en 2026 par Wan/LTX/HunyuanVideo-1.5
  en efficacité VRAM ; Mochi garde l'avantage licence, SVD l'avantage légèreté relative.

## Tableau sourcé
| Critère | Stable Video Diffusion (Stability AI) | Mochi 1 Preview (Genmo) |
|---|---|---|
| Tâche | Image-to-video seulement, pas de prompt texte | Text-to-video |
| Sortie | 14 frames (SVD) ou 25 frames (SVD-XT), 576×1024, fps 3–30 | 480p, jusqu'à 163 frames ≈ 5,4 s à 30 fps |
| Paramètres | ~1,5B (UNet vidéo) | 10B AsymmDiT + VAE 362M + encodeur T5-XXL |
| Temps officiel | ~100 s (14 f.) / ~180 s (25 f.) sur A100 80 Go, réglages par défaut | Non publié par Genmo ; implémentation de référence ~60 Go VRAM, ≥1 H100 recommandé |
| VRAM réduite | <8 Go avec offload + chunking (diffusers, registre local §9) | diffusers bf16 ~22 Go ; ComfyUI FP8 <20 Go ; GGUF Q4 rapports 8–12 Go (communauté, non officiel) |
| Plus petit pack complet | Poids fp16 ~4,5 Go | GGUF Q3_K_M + T5 Q4_0 + VAE FP8 = 7,67 Go de téléchargement |
| Licence | Stability AI Community License : commercial gratuit sous 1 M$ de CA annuel, entreprise au-delà | Apache-2.0 code + poids : commercial libre |
| État 2026 | Figé depuis XT 1.1 (2024), API officielle retirée | Preview 480p figée, HD 720p annoncée jamais livrée |

## Lecture pour cet utilisateur
- Pubs clients ([boulangerie] etc.) : la licence SVD est utilisable sous le seuil de CA,
  mais relire le texte avant usage commercial ; Mochi Apache-2.0 ne pose aucune question.
- Besoin réel = animer une image produit/personnage : SVD correspond à la tâche,
  Mochi non (il invente depuis du texte, identité non préservée).
- Besoin = scène inventée depuis un prompt : Mochi correspond, SVD non.
- Dans les deux cas, sur la VM actuelle : génération hébergée gratuite sans filigrane
  (règle d'enchaînement des outils) + montage/motion design local.
- « Illimité » local n'existe qu'avec un GPU : sur CPU, un clip SVD/Mochi se compte
  en heures théoriques et en risque OOM, donc zéro clip livrable par jour.

## Pièges fréquents
- Confondre taille du fichier GGUF et RAM d'exécution : activations + VAE + encodeur
  s'ajoutent ; le pack Mochi de 7,67 Go dépasse déjà la RAM libre de la VM (~0,8–2 Go).
- Croire les tutoriels « Mochi sur 12 Go » sans noter : rapports communautaires,
  offload lourd, clips courts, temps très longs — pas une exigence officielle.
- Présenter SVD comme text-to-video : aucun conditionnement texte dans les poids publics.
- Oublier que 576×1024 (SVD) et 480p (Mochi) devront être recadrés/upscalés vers 720×1280,
  avec perte visible ; prévoir l'étape dans le budget temps.

## Déroulé de décision
1. Identifier la tâche : animer une image existante ou inventer une scène ?
2. Vérifier la machine réelle (GPU, VRAM, RAM libre mesurée, pas théorique).
3. Comparer au tableau ci-dessus ; si aucun GPU, conclure et basculer en hébergé.
4. Si GPU futur : choisir selon le palier VRAM (voir video-locale-pc-gpu-minimal-choix).
5. Relire la licence du modèle retenu avant tout téléchargement de poids.

## Sources (lues le 12 déc. 2026)
- Carte modèle Mochi / README officiel : https://huggingface.co/genmo/mochi-1-preview
- SVD-XT officiel : https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt
- Registre local §9 (exigences vérifiées) : ~/workspace/tools/REGISTRE-OUTILS.md
- Packs GGUF Mochi mesurés : https://modelfit.io/video/mochi-1/

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
