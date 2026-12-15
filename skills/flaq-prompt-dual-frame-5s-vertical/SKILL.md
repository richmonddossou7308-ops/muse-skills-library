# Flaq — prompt dual-frame 5 s vertical (vérifié 13 déc. 2026)

## Contexte outil
- https://flaq.ai/free-ai-video-generator/ : MiniMax H3 annoncé, sans compte, sans filigrane annoncé, audio intégré, 9:16 possible.
- Durée/résolution/fps non publiés : le prompt demande 5 s vertical, la mesure ffprobe décide.
- Licence commerciale du gratuit non publiée clairement : brouillon/test tant que non clarifiée.

## Préparation des frames
- Début et fin même cadrage 720×1280, même personnage/produit, lumière cohérente.
- Fin = état final atteignable en 5 s (pas de téléportation, pas de changement de tenue).
- Assets non sensibles uniquement ; personne réelle = consentement documenté.

## Gabarit de prompt (EN, court)
« Vertical 9:16, 5 seconds, one continuous shot. Start exactly from the first image, end exactly on the last image. [Sujet] [action unique simple]. Camera: [lent push-in / fixe / léger pan]. Keep face, outfit, product shape, colors and background identical. Natural motion, no morphing, no extra limbs, no text, no watermark. Ambient sound only, no speech. »

## Règles de rédaction
- Une seule action par clip de 5 s ; verbes physiques concrets, pas d'émotions abstraites.
- Verrouiller identité : visage, tenue, produit, fond, couleurs répétés dans chaque clip d'une série.
- Audio natif = ambiance seulement ; voix off originale gardée entière au montage, jamais découpée mot à mot.
- Pas de texte à l'écran demandé au modèle : titres/prix ajoutés au montage motion design.

## QA d'acceptation
1. ffprobe : durée ~5 s, 720×1280 (sinon écarté du livrable), fps, audio présent ou non.
2. Frames début/milieu/fin : identité stable, 4 coins sans filigrane/tag.
3. Mouvement lisible en muet ; pas de morphing produit/visage.
4. Échec = régénérer une fois avec prompt simplifié, puis changer de route (Flow/Vids/LoreMotion/Flyne), sans acharnement.

## Place dans la chaîne
- Prompting pour la route test Flaq, après LoreMotion/Flyne, avant Movoa ; livrable seulement après QA complète.

## Sources
- https://flaq.ai/free-ai-video-generator/ (consulté 13 déc. 2026)
