# Audio synchronisé natif : pas de voie CPU locale
## Fait de base
Aucun candidat CPU réel ne génère vidéo+audio synchronisés : AnimateDiff-Lightning,
Wan2.1/2.2 T2V/I2V, LTX 0.9.x, FramePack, Pyramid, Allegro, Open-Sora sont muets.
Audio sync vrai commence à LTX-2/2.5 (22B, pack ~66 GiB, gated, communauté)
et MiniMax H3 (pack quantifié ~42,5 Go) : GPU sérieux, registre §13-14.
## Trois routes honnêtes
1. Hébergé audio natif : Flow Veo Lite/Omni crédits jour, LoreMotion H3 720p 5 s
   gratuit sans filigrane annoncé, Vids réserve mensuelle. Vérifier filigrane export.
2. Voix off séparée + personnage muet : Bella entière jamais découpée mot à mot,
   clips I2V hébergés disant les paroles en génération, retiming par segment,
   motion design début à fin. Synchro segment, pas phonème : le dire.
3. Lip-sync post : Wav2Lip rejeté qualité par utilisateur, DH_live_mini prototype,
   Sync.so/HeyGen gratuits filigranés écartés, payants seulement avec accord.
## Choisir selon exigence
- Bouche exacte chaque mot + visage fidèle : hébergé audio natif, pas de promesse locale.
- Voix Bella imposée : route 2, personnage généré disant texte, audio remplacé Bella.
- Deadline jour même quota épuisé : motion design + voix off, personnage en médaillon
  ou plan produit, annoncer remainder.
- Pub produit sans personnage parlant : voix off + motion design local suffit souvent.
## Pièges
- Wan S2V consomme un audio mais 14B classe 80 Go VRAM officielle : pas CPU.
- LTX 0.9 distilled GGUF muet malgré nom LTX : ne pas confondre avec LTX-2.5.
- Sous-titres mot à mot ne sont pas du lip-sync ; les présenter comme tels trompe.
- Son généré hébergé parfois anglais parasite : remplacer par voix off au montage.
## Déroulé
1. Écrire exigence bouche : exacte phonème, segment, ou aucune.
2. Vérifier quota hébergé du jour avant storyboard.
3. Générer clips 5 s, QC bouche frames, retimer sur voix entière.
4. Loudnorm, sous-titres pilule, motion design, ffprobe, journal quota.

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
