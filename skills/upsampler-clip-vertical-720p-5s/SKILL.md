# Upsampler — clip vertical 5 s → 720x1280 (vérifié 13 déc. 2026)
## Paramètres
- Page : https://upsampler.com/free-video-generator-no-signup — modèle, image d'entrée optionnelle (PNG/JPG/WEBP), prompt, ratio, durée 2-5 s.
- Ratio portrait 9:16 si proposé ; sinon ratio vertical le plus proche puis recadrage contrôlé au montage (ne pas étirer).
- Durée 5 s pour le clip utile (quota : voir skill choix modèle ; tester d'abord en 2 s modèle léger).
- Image de départ : même image détourée/validée pour tous les clips d'une série (ressemblance), visage et produit nets, aucun texte à lire dans l'image (texte/prix/logo = motion design par-dessus).
## Prompt (anglais, une action)
Structure : sujet + action unique + caméra + lumière + style + contrainte de stabilité.
Exemple I2V produit : "The woman smiles and lifts the pastry box toward the camera, slow push-in, warm bakery light, photorealistic, keep face and outfit identical, no text, no watermark."
Exemple décor : "Slow dolly forward through a lively Cotonou market at golden hour, people walking naturally, cinematic, stable horizon, no text."
- Décrire le mouvement, pas seulement la scène (conseil officiel Upsampler). Une seule action par clip de 5 s.
- LTX audio : ajouter l'ambiance voulue ("natural market ambience, no speech") ou prévoir de couper l'audio.
- Éviter : "tight dress + mouth wide open" et formulations suggestives (filtre automatique, refus possibles) ; formuler neutre.
## Conformage 720p (le gratuit sort en 480-512p)
1. Télécharger le MP4, ffprobe (durée/résolution/fps/audio), frames coins = filigrane.
2. Upscale : skill upsampler-upscale-video-gratuit-720p (RelayVSR/GAN quota, Real-ESRGAN navigateur illimité) ou pipeline local RIFE+Real-ESRGAN/ffmpeg.
3. Sortie finale 720x1280 exactement (downscale si ~1080p), 5 s, audio validé ou remplacé, loudness mesurée.
4. QC visage/mains/produit frame par frame ; si déformation : régénérer autre modèle/jour ou basculer chaîne gratuite, ne pas livrer.
## Journal par clip
Date, modèle, durée demandée, ratio, prompt exact, image de départ, quota avant/après si affiché, résolution native mesurée, upscale utilisé, verdict QC.

## Règles non négociables (utilisateur, Bénin)
- Sortie livrable 720p vertical 720x1280, clips image-to-video de 5 s enchaînés ; jamais 1080p sauf demande explicite (downscale si l'upscale rend ~1080p).
- Aucun filigrane visible livré ; si un filigrane apparaît à l'export réel, écarter le clip, ne pas rogner un logo.
- Aucun paiement, aucun compte (Upsampler ou Hugging Face), aucune clé sans accord explicite de l'utilisateur.
- Aucun contournement : pas de multi-comptes, rotation IP/VPN pour quota, script/bot/scraping (les Terms Upsampler interdisent l'accès automatisé hors API), pas de fausse identité.
- Consentement réel pour visage/voix/produit d'une vraie personne ; pas d'usurpation, pas de contenu explicite ni impliquant des mineurs (interdits Upsampler, filtre automatique).
- Voix off gardée entière, jamais découpée mot à mot ; l'audio natif LTX ne remplace pas la voix off validée sans écoute.
- Annoncer honnêtement : natif 480-512p upscalé ≠ 720p natif ; quota consommé ; ce qui est mesuré vs estimé.
## Vérification avant annonce
- ffprobe : durée, résolution, fps, audio présent/absent, poids. Frames extraites inspectées (visage, mains, texte, 4 coins filigrane).
- Relire la page officielle le jour même : modèles, quota et prix changent vite. Dater tout chiffre.
