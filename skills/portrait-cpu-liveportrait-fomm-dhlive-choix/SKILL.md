# Portrait animé sur CPU : choisir selon l'entrée disponible
## Arbre de décision
1. Audio seul + photo, bouche synchronisée exigée : DH_live_mini / Wav2Lip déjà
   traités vague 24 ; qualité bouche limitée, le dire, hébergé si client exige propre.
2. Vidéo pilote d'expressions + photo : LivePortrait, meilleur transfert expression.
3. Vidéo pilote + image quelconque, budget minimal : FOMM 256x256, qualité datée.
4. Aucune pilote, prompt seul : pas de portrait fidèle CPU, hébergé I2V.
## LivePortrait faits
- ~130M paramètres, base ~522 Mo fp32 disque, ~261 Mo fp16 résident, repo total 2,14 Go.
- 256x256 cœur, source max 1280, sortie 25 fps ; 12,8 ms/frame RTX 4090 officiel rapporté.
- Code MIT ; piège : modèles InsightFace détection non commerciaux recherche seulement.
  Usage commercial pub : remplacer détection ou obtenir droits, ne pas ignorer.
- Pensé CUDA, onnxruntime-gpu épinglé ; CPU possible en principe petit modèle,
  mais aucun temps CPU officiel : test 25 frames chronométré obligatoire avant promesse.
- Animaux : op CUDA MultiScaleDeformableAttention à compiler, hors CPU.
## FOMM faits
- Poids ~228 Mo, sortie 256x256, mode CPU officiel, transfert mouvement image+pilote.
- Visages surtout, fond et cheveux fragiles, upscale obligatoire vers 720p = mou.
- Utile prototype, mascotte, plan court masqué en motion design, pas présentatrice pub.
## Règles présentatrice / personnage
- Même image de départ détourée sans fond bleu pour tous clips, ressemblance d'abord.
- Pilote : visage frontal neutre frame 1, tête centrée, pas de main sur visage.
- Bouche : LivePortrait transfère expression, ne crée pas lip-sync audio seul ;
  combiner audio->mouvement (JoyVASA 8 Go VRAM GPU) hors CPU actuel.
- Consentement personne réelle et pilote : accord explicite, journal.
## Test d'admission CPU
1. 25 frames 256x256 chronométrées, RAM pic notée.
2. Extrapoler 5 s = 125 frames ; si >30 min, hébergé ou plan plus court.
3. QC identité frame 1/60/125, dents, yeux, bord détourage.
4. Upscale seulement après QC, composition motion design par-dessus.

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
