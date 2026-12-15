# Wan 2.2 I2V A14B sur Space ZeroGPU — paramètres 5 s vertical (code lu 13 déc. 2026)
## Périmètre réel (app.py r3gm/wan2-2-fp8da-aoti-preview, famille zerogpu-aoti)
- Image-to-video seulement (image requise, dernière image optionnelle pour guider la fin).
- Modèle : merge Lightning tiers du I2V-A14B, fp8 dynamique, 4-8 steps, guidance 1.
- MAX_DIM 832, MIN_DIM 480, multiples de 16 : vertical 9:16 recadré en 480x832.
- Ce n'est donc PAS du 720x1280 natif : upscale x1,5 au montage, à annoncer honnêtement.
- FIXED_FPS 16, frames 8-160 : 5 s = 81 frames ; défaut UI 3,5 s, régler 5,0 explicitement.
- Interpolation RIFE optionnelle x2/x4/x8 (32/64/128 fps) : coûte du quota, rester à 16 fps sauf besoin.
- Safety checker NSFW sur la dernière frame : un blocage peut arriver sans rapport avec le prompt.
- Export MP4 direct sans filigrane dans le code lu ; vérifier chaque fichier visuellement.
## Réglages recommandés clip pub 5 s
- Image de départ : 720x1280 ou plus, sujet entier visible, marges car recadrage centre possible.
- Durée : 5,0 s (81 frames). Steps : 6 (compromis) ; 4 si quota serré, 8 si clip héros.
- Guidance 1 et 1 (Lightning) : monter la guidance multiplie le temps réservé par 2,4 dans le code.
- Safe Mode : +30 % de durée réservée ; l'activer seulement si les échecs de timeout se répètent.
- Seed fixe notée pour reproduire ; prompt = une action unique + mouvement caméra + lumière.
- Negative prompt par défaut du Space (chinois, anti-flou/anti-texte) : le garder sauf raison précise.
- Dernière image : seulement si la fin doit raccorder au clip suivant (chaînage 5 s).
## Coût quota estimé depuis la formule du code (à mesurer en vrai)
- Formule : 15 + steps x 5 x (frames x W x H / (81x832x624))^1,5, guidance>1 x2,4, safe x1,3.
- Vertical 480x832, 81 frames, 6 steps, guidance 1 : ~35 s réservées, ~46 s en Safe Mode.
- Taille xlarge = quota x2 : ~70 s (sans safe) à ~92 s (safe) de quota par clip.
- Compte gratuit 300 s/jour : environ 3-4 clips/jour. Anonyme 120 s : 1 clip, parfois zéro si safe.
- Ce sont des estimations de réservation, pas des mesures : noter le quota avant/après le clip test.
## Workflow montage 720p
1. Générer les clips 480x832 16 fps, un par plan de 5 s, image de départ = vraie photo/produit.
2. Télécharger, ffprobe : durée, résolution, fps réels ; renommer plan01, plan02…
3. Upscale propre vers 720x1280 au montage (lanczos/Real-ESRGAN si dispo), jamais annoncer natif.
4. Voix off entière par-dessus, sous-titres et motion design au montage, audio nivelé fort.
5. Contrôle frame par frame : identité, mains, étiquettes produit, texte parasite, filigrane.
6. Si un plan échoue 2 fois au même endroit : changer d'angle d'image, pas seulement de seed.
## Limites honnêtes
- 16 fps natif : mouvement moins fluide que Vids/Flow ; RIFE peut aider mais coûte du quota.
- fp8 + Lightning 4-8 steps : détails fins et texte sur produit souvent dégradés.
- File ZeroGPU partagée : attente variable, priorité basse en anonyme, échecs possibles.
- Upload sur Space tiers : pas de visuel client confidentiel sans accord explicite.
## Règles utilisateur
- 720p vertical livrable, clips 5 s, aucun filigrane, aucun paiement/compte sans accord.
- Ne jamais promettre un nombre de clips/jour sans le quota mesuré du jour.
- Chaîne gratuite : Flow/Vids/LoreMotion d'abord, ce Space ensuite, Movoa/CogVideoX en relais.
## Sources
- https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview/blob/main/app.py (lu 13 déc. 2026)
- https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster
- https://huggingface.co/docs/hub/en/spaces-zerogpu.md
## Checklist clip
- Image de départ nette, sujet entier, marges pour le recadrage 480x832.
- Durée réglée à 5,0 s, steps 6, guidance 1/1, seed notée.
- Prompt une action, negative prompt par défaut conservé.
- Quota avant génération relevé, Safe Mode décidé en connaissance de cause.
- Fichier téléchargé et mesuré ffprobe avant montage.
- Upscale 720x1280 annoncé comme upscale dans le compte rendu.
- Contrôle visuel complet avant livraison, aucun filigrane toléré.
- Prompt, seed et paramètres archivés avec le clip livré.
