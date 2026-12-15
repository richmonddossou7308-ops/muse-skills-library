# Pipeline basse résolution -> 720p sur CPU
## Principe
Générer petit et peu de frames, interpoler le mouvement, upscaler seulement les
clips retenus. L'inverse (upscale puis interpolation) multiplie le coût RIFE.
## Ordre imposé
1. Génération 384x672 ou 512x512, 8 fps, 16-40 frames selon voie.
2. QC frames brutes : mouvement, visage, mains, texte parasite. Rejeter avant post.
3. RIFE ONNX CPU x3 (8->24 fps) à basse résolution : modèle 11-21 Mo, MIT.
   Temps registre ~1,4 s/frame interpolée en 540x960 ; à 384x672 prévoir moins, mesurer.
4. Upscale tuilé Real-ESRGAN ONNX x4 installé : 64x64->256x256 en 7,8 s mesuré,
   tuile 256x256 ~2 min ; donc upscale image par image d'une vidéo = très lent.
5. Alternative réaliste vidéo : ffmpeg lanczos + sharpen léger + grain, ou ESRGAN
   seulement sur frames héros / poster, pas 120 frames.
6. Conformage final 720x1280, fps constant, loudnorm, ffprobe.
## Budgets chiffrés par clip 5 s
- Génération AnimateDiff-Lightning 40 f. 8 fps : ~13 min théoriques CPU.
- RIFE x3 : 80 frames interpolées, ordre minutes à basse résolution.
- ESRGAN x4 120 frames 720p : heures, à refuser sauf deadline jour+ et accord.
- ffmpeg upscale 120 frames : secondes à minutes, qualité moindre mais livrable.
## Règles qualité
- Ne jamais upscaler un défaut : mains fondues et texte inventé grossissent.
- Produit/texte/prix : jamais générés, composités nets en motion design par-dessus.
- Grain léger final masque douceur upscale et harmonise clips d'outils différents.
- Comparer frame avant/après à 200 pour cent sur visage et bords produit.
## Variantes par source
- Hébergé 720p natif : pas d'upscale, RIFE seulement si fps faible ou saccades.
- Movoa 480p : RIFE léger si besoin + ffmpeg lanczos vers 720x1280, annoncer upscalé.
- Image fixe sd.cpp 512 : upscale ESRGAN 1 image acceptable, puis Ken Burns ffmpeg.
## Déroulé et journal
1. Noter résolution native réelle, jamais annoncer 720p natif si upscalé.
2. Chronométrer 10 frames RIFE et 1 frame upscale avant série complète.
3. Extrapoler, annoncer total, obtenir accord si > deadline.
4. Livrer avec mention interne natif/upscalé dans journal, pas forcément à l'écran.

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
