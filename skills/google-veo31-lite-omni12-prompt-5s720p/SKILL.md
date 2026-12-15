---
name: google-veo31-lite-omni12-prompt-5s720p
description: "Use when writing image-to-video prompts for Google Flow Veo 3.1 Lite 4/6/8s or Omni Flash 1.2 exact 5s at 720p, including native audio direction. Not for retired Veo Fast/Quality workflows or long multi-scene single generations."
---

# Prompts Veo 3.1 Lite / Omni 1.2 — plans courts 720p

## Contraintes à respecter dans le prompt
- Veo 3.1 Lite Flow : 4, 6 ou 8 s en 720p ; pas de 5 s natif.
- Pour un montage en plans de 5 s, générer Lite 6 s et trimmer, ou Omni Flash 1.2 exactement 5 s.
- Omni Flash 1.2 Flow : 3-10 s sans abonnement, 720p à 3 crédits/seconde.
- Un plan = une action principale + un mouvement caméra + une fin raccordable.
- L'image source porte identité, tenue, produit et décor ; le prompt décrit surtout le changement.
- Ne pas demander de texte lisible, prix, numéro ou logo nouveau dans la génération.
- Audio natif possible : dialogue court, ambiance et effets doivent être écrits explicitement.
- Si la voix finale sera ajoutée au montage, demander silence ou ambiance très basse pour éviter une double voix.

## Anatomie d'un prompt efficace
1. Verrouillage : « Keep the exact person, outfit, product and background from the image. »
2. Action : verbe observable, amplitude faible, début et fin nets.
3. Caméra : fixe, push-in lent, panoramique léger ; un seul mouvement.
4. Lumière/rythme : continuité avec l'image, aucun flash ni changement de décor.
5. Audio : phrase exacte entre guillemets ou « no speech, soft market ambience only ».
6. Interdits utiles : no new objects, no text, no logo change, no extra fingers, stable face.
7. Fin : « settle into a clean final pose for editing ».

## Exemples prêts à adapter
- Produit : « Keep the exact product and label. A hand lifts it 10 cm toward camera and holds it steady. Slow push-in, soft daylight, no speech, gentle room tone, no new text. »
- Présentatrice : « Keep her exact face and outfit. She smiles, nods once and gestures to the product beside her. Locked camera, natural lip movement only if speaking, clean final pose. »
- Dialogue court : « She says clearly in French: “Découvre le pack dès aujourd'hui.” Warm voice, quiet room, no music, mouth synchronized, then smile and hold. »
- Concert : « Keep the singer facing the crowd. She raises one arm on the beat while phone lights sway. Slow dolly-in, crowd ambience low, no readable signs. »
- Nourriture : « Steam rises from the exact dish as the camera pushes in slowly. No hands enter frame, no new ingredients, soft kitchen ambience. »
- Avant/après : utiliser première+dernière frame plutôt qu'un long prompt de transformation.

## Erreurs coûteuses
- Redécrire l'image en détail contradictoire : dérive d'identité et de produit.
- Trois actions en 5 s : mains et visage se déforment.
- Dialogue long : bouche et langue deviennent instables ; une phrase courte maximum.
- Demander 1080p/4K alors que le brief est 720p et les crédits rares.
- Générer les variantes avant d'avoir validé le premier plan.
- Confondre SynthID invisible avec un logo visible ; contrôler les coins, ne pas « nettoyer » SynthID.

## Sources
- https://support.google.com/flow/answer/16352836
- https://support.google.com/flow/answer/16526234
- https://support.google.com/gemini/answer/16126339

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
