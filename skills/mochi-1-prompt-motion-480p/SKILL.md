# Prompts et motion Mochi 1 en 480p

## Forces et limites du modèle
- Point fort revendiqué par Genmo : adhérence au prompt et qualité de mouvement, style photoréaliste.
- Limite officielle : mouvements extrêmes parfois déformés, contenu animé faible.
- Entrée texte seule : aucun visage, produit ou logo imposé par photo de départ.
- Sortie 848x480, 30 fps, 163 frames maximum utile soit environ 5,4 s.
- Prompt en anglais détaillé recommandé ; T5-XXL comprend les descriptions longues.

## Formule de prompt qui marche
- Sujet unique et précis : âge, tenue, couleur dominante.
- Action physique simple et lisible en 5 secondes : marcher, verser, ouvrir, sourire en tournant la tête.
- Décor concret : marché, atelier, plage, rue de Cotonou, lumière du matin.
- Caméra explicite : tracking shot, slow dolly in, static tripod, close-up then reveal.
- Style : photorealistic, natural skin, cinematic daylight, shallow depth of field.
- Éviter : foule dense, texte à lire, logos, mains en gros plan prolongé, acrobaties, changements de scène.

## Exemples prêts à adapter
- Produit : A hand places a golden croissant on a white plate in a bright bakery, steam rising, slow dolly in, photorealistic, morning window light.
- Personnage : A young woman in a colorful wax dress walks through a sunny market carrying a woven basket, camera tracking beside her, natural motion, photorealistic.
- Ambiance : Waves roll onto a sandy beach at golden hour, palm shadows moving in the wind, slow aerial push in, photorealistic.
- Atelier : A mechanic in blue overalls tightens a bolt on a car engine, sparks of daylight on metal, close-up tracking shot, photorealistic.
- Garder un seul verbe d'action principal par clip ; enchaîner plusieurs clips au montage plutôt que tout demander en 5 s.

## Réglages de génération
- Frames : 85 pour tester vite, 163 pour le clip complet de 5,4 s.
- Steps : environ 50 ; cfg guidance 4.5 comme les exemples officiels.
- Seed fixe pendant les comparaisons, puis varier le seed pour choisir la meilleure prise.
- Générer 3 à 4 prises courtes et garder la meilleure vaut mieux qu'un seul clip long raté.
- Noter prompt, seed, frames et chemin FP8/BF16/GGUF pour reproduire une prise validée.

## Contrôle qualité avant livraison
- Regarder en plein écran : mains, doigts, visages, dents, objets qui fusionnent.
- Vérifier la cohérence du sujet du début à la fin et l'absence de texte inventé.
- Rejeter les prises avec déformation, même si le prompt est respecté.
- Aucun filigrane ne doit apparaître ; le local Apache-2.0 n'en impose pas.

## Passage au 720p demandé
- Le natif reste 480p : annoncer honnêtement génération 480p puis upscale 720p.
- Upscale lanczos ou modèle d'upscale vidéo, puis contrôle des visages et des contours.
- Vertical 720x1280 : recadrer en suivant le sujet ou composer avec fond flou assumé, jamais étirer.
- Ajouter voix, musique, sous-titres et motion design au montage, synchronisés sur le clip validé.
- Pour une pub : Mochi fournit le plan en mouvement, pas la mise en page finale.

## Quand ne pas choisir Mochi
- Besoin d'une image de départ exacte, d'un produit réel ou d'un visage imposé : choisir un image-to-video.
- Besoin de dialogue lip-sync : Mochi ne parle pas, ajouter voix off au montage.
- Besoin de 720p natif ou de clips longs : Mochi Preview ne le fournit pas.

## Sources
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/mochi

## Itération prise par prise
- Première passe : 85 frames, 3 seeds, prompt inchangé.
- Garder la prise au mouvement le plus propre, pas la plus spectaculaire.
- Deuxième passe : ajuster un seul élément, caméra ou action.
- Troisième passe : 163 frames seulement sur la formule validée.
- Comparer les prises en boucle, son coupé, avant de choisir.
- Noter les formulations qui déforment les mains pour les éviter ensuite.
- Préparer le plan suivant pendant que le GPU calcule la prise en cours.
- Valider le mouvement avant tout upscale, voix ou motion design.
