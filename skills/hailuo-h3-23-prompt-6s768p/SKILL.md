---
name: hailuo-h3-23-prompt-6s768p
description: "Use when writing hosted Hailuo 2.3, 2.3-Fast or MiniMax H3 image-to-video prompts around 5-6 seconds and 768p, with native audio and reference control. Not for local H3 installation or free watermark-free delivery claims."
---

# Prompts Hailuo 2.3 / MiniMax H3 — 6 s 768p et audio natif

## Spécifications officielles utiles
- MiniMax H3 API/produit : 4-15 s, 768P ou 2K, 24 fps, audio stéréo natif selon la documentation MiniMax.
- H3 accepte texte, image, première/dernière frame et références multimodales selon le mode.
- Hailuo 2.3 : texte-à-vidéo et image-à-vidéo, 768p 6/10 s et 1080p 6 s.
- Hailuo 2.3-Fast : image-à-vidéo, mêmes grandes durées/résolutions, positionné valeur/vitesse.
- Coûts Hailuo grand public publiés : 2.3 768p 6 s = 25 crédits, 768p 10 s = 50, 1080p 6 s = 50.
- API MiniMax de référence : H3 768P 0,08 $/seconde de sortie ; H3-Highspeed 768P 0,06 $/seconde, hors entrées éventuelles.
- API legacy : Hailuo 2.3 768P 6 s = 0,28 $ ; 2.3-Fast 768P 6 s = 0,19 $.
- Ces prix API exigent compte/clé/paiement : ne pas les présenter comme gratuits.
- Pour le brief 720p, générer 768p puis downscale propre en 720p au montage.

## Prompt image-to-video 5-6 s
1. Verrouiller identité, tenue, produit et décor de l'image.
2. Une action physique claire, avec trajectoire et point d'arrêt.
3. Caméra unique : fixe, push-in, tracking latéral léger ou orbite très lente.
4. Physique matière : tissu, vapeur, liquide, cheveux, seulement si visible dans l'image.
5. Audio H3 : dialogue court exact, ambiance, effets synchrones ; ou silence demandé.
6. Fin stable pour couper à 5 s sans geste interrompu.
7. Interdire texte nouveau, logo modifié, mains supplémentaires et changement de visage.

## Exemples
- « Keep the exact presenter and product. She turns the product slightly toward camera and smiles. Slow push-in, stable hands, soft room ambience, no speech, clean final hold. »
- « The exact fabric ripples once in a gentle breeze, colors and pattern unchanged. Locked camera, natural daylight, faint market ambience, no people enter frame. »
- « She says in French: “Commande dès aujourd'hui.” Warm clear voice, synchronized lips, quiet room, no music, then a confident smile. »
- « Steam curls upward from the exact dish while the camera glides in slowly. No new ingredients, no hands, subtle kitchen sounds. »

## Choix de mode
- Mouvement simple depuis photo : 2.3-Fast 768p 6 s si disponible.
- Physique/expression plus exigeante : 2.3 ou H3.
- Dialogue et son synchrones : H3, phrase courte, langue explicitement nommée.
- Cohérence multi-références : H3 références, mais chaque référence doit avoir un rôle écrit.
- Première+dernière frame : prompt de transition continue, pas deux scènes.

## Sources
- https://platform.minimax.io/docs/guides/models-intro
- https://platform.minimax.io/docs/pricing/overview
- https://hailuoai.video/tools/hailuo-2-3-model

## QA avant livraison
- Vérifier durée, résolution et ratio réels avec ffprobe, pas l'étiquette de l'interface.
- Extraire des frames au début, au milieu et à la fin ; chercher logo, étoile ou texte incrusté.
- Écouter l'audio natif : langue, voix parasite, musique sous droits, bouche désynchronisée.
- Contrôler mains, visage, produit, prix et texte ; aucun prix ni contact inventé.
- Normaliser ensuite en 720p vertical si le brief l'exige, sans prétendre que l'upscale crée du détail.
- Garder prompt, image source, modèle exact, date, coût en crédits et réglages dans un manifeste.
- Signaler toute réserve visible au lieu de la masquer par un recadrage destructeur.
- Ne jamais retirer un filigrane obligatoire ni contourner une limite de compte.

## Fiche de production à remplir
- Brief et durée finale visée, en secondes et nombre de plans.
- Image source de chaque plan, ratio et droits d'utilisation.
- Modèle exact choisi et raison du choix face aux alternatives.
- Coût prévu par génération et budget total de crédits.
- Nombre de retakes financés, distinct du nombre de plans finaux.
- Réglages : durée, résolution native, ratio, audio demandé.
- État du filigrane visible vérifié sur le premier export.
- Licence commerciale applicable au plan réellement utilisé.
- Fichier livré, résolution finale et réserves annoncées.
- Date de revérification des limites officielles avant le prochain lot.
