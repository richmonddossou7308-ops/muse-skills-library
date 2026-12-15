# AnimateDiff-Lightning CPU (ByteDance, SD1.5)
## Faits officiels (HF ByteDance/AnimateDiff-Lightning, lu 13 déc. 2026)
- Modules distillés 1/2/4/8 steps, 908-909 Mo chacun, licence CreativeML OpenRAIL-M.
- 1-step = recherche seulement ; qualité annoncée bonne en 2/4/8 steps.
- Base SD1.5 obligatoire, licence de la base en plus ; scheduler EulerDiscrete trailing.
- Motion LoRAs recommandées force 0,7-0,8 ; test auteur 576x1024 8 s 30 fps sur GPU.
- Plus de 10x plus rapide que AnimateDiff original selon les auteurs.
## Temps CPU sourcé et planification
- Registre local : ~20 s/frame CPU en 4 steps (doc Tenstorrent citée), soit
  16 frames ≈ 5 min 20 pour 2 s à 8 fps, ~2 min 40 de calcul par seconde de vidéo.
- Sur 4 cœurs partagés chargés : prévoir plus lent, mesurer 4 frames d'abord.
- 5 s à 8 fps = 40 frames ≈ 13 min théoriques avant upscale ; deadline serrée = hébergé.
## Réglages de départ basse RAM
1. Résolution 384x672 ou 512x512 max, 16 frames, 4 steps, CFG bas propre Lightning.
2. Base SD1.5 légère déjà présente si possible ; ne pas télécharger 5 bases.
3. fp32 CPU par défaut diffusers = RAM élevée ; préférer sd.cpp si build supporte
   --motion-module (vérifier --help du binaire installé, absent du build registre).
4. Générer à 8 fps puis RIFE x2/x3 vers 24 fps plutôt que générer 24 fps natif.
5. Upscale après sélection seulement, jamais avant QC des frames.
## Usages honnêtes
- Boucles décor, fond animé, texture, plan d'ambiance stylisé SD1.5.
- Pas de visage fidèle, pas de texte produit lisible, pas de mains fiables en gros plan.
- Pub [boulangerie] : décor seulement, produit réel détouré par-dessus en motion design.
## Échecs fréquents
- Steps 25 sur checkpoint Lightning : hors distribution, lent et dégradé.
- Base SDXL avec module SD1.5 : incompatible.
- Résolution 720x1280 native CPU : activations et temps explosent, générer bas.
- Confondre OpenRAIL-M avec Apache : restrictions d'usage à transmettre.
## Déroulé
1. Prompt décor simple, mouvement unique, pas de texte dans l'image.
2. Test 16 frames chronométré, extraction frames 1/8/16, verdict mouvement.
3. Si retenu : RIFE puis upscale tuilé, conformage 720x1280 ffmpeg.
4. Journal : base, module steps, seed, temps/frame mesuré.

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
