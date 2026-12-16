---
name: popup-papercraft-3d-charniere
description: Construire une scène pop-up papercraft 3D ou 2D en code (three.js ou Canvas) où des cartes imprimées se déplient sur charnières depuis un sol imprimé, objectif macro tilt-shift, ombres douces teintées, export vidéo vertical 720x1280. Use when le brief demande un livre pop-up, un diorama papier qui s'ouvre, une ville/boutique en papier plié ou une page qui se déploie. Not for le collage papier plat image par image (paper-cutout), le diorama multicouche sans charnières (openmotion-paper-diorama), ni une pub collage complète (paper-collage-ad).
---

# Pop-up papercraft à charnières

Méthode originale inspirée de l'étude du dépôt MIT xikhar/papercraft (lu le
15 déc. 2026, aucun code copié ni exécuté). Le kit amont n'est pas installé :
on reconstruit la méthode avec three.js et Playwright déjà présents ici.

## Ce qui fait lire « modèle papier photographié »

- Papier mat, jamais brillant : rugosité maximale, aucune réflexion spéculaire.
- Chaque pièce est un petit collage imprimé en couches, avec un accent
  contrasté, pas une couleur unie de synthèse.
- Bord de coupe fin et sombre, liseré pâle du côté éclairé : c'est le signe
  le plus fort de l'épaisseur réelle de la carte.
- Ombres douces teintées par la couleur du monde, jamais gris neutre.
- Monde dense en pièces trapues ; le vide lit « scène 3D », la densité lit
  « maquette ».
- Objectif macro tilt-shift regardant vers le bas dans le monde : profondeur
  de champ courte, haut et bas du cadre légèrement flous.

## Structures de pièces

Choisir par fonction, étendre au besoin : croix emboîtées (arbres, buissons),
plats en couches (façades), boîtes et prismes pliés (maisons, toits), dômes,
eau imprimée, et decks/ponts/escaliers construits pour tout ce qui se marche.
Un personnage est fait de cartes qui ne se coupent jamais entre elles :
vérifier les volumes balayés pendant la marche, pas seulement la pose neutre.

## Mouvement et son

- Charnières calmes : montée avec léger dépassement puis verrouillage, ressort
  papier amorti, balancement au vent faible et désynchronisé par pièce.
- Horloge fixe déterministe : chaque frame est une fonction du temps t,
  jamais de l'horloge murale ; boucles et raccords vérifiés à la frame près.
- Foley papier procédural : froissement, pli, pose de carte, synchronisés sur
  les contacts visibles ; un son pour chaque action, discret.

## Cadrage et export (règles [nom])

- Vertical 720x1280 par défaut, jamais HD ; le même monde se recadre en
  rapprochant l'objectif sur le petit côté, sujet hors des zones de caption
  des plateformes (bas et droite).
- Texte français budgété avant le rendu : libellés courts, aucun débordement,
  vérifié sur frames extraites, pas seulement dans le code.
- Capture headless Playwright frame par frame puis ffmpeg H.264 ; mesurer
  durée, résolution, taille et relire une planche contact avant livraison.
- Aucun watermark ; assets uniquement réels fournis ou CC0/OFL documentés.

## Limites machine

Sans GPU, three.js passe par le rendu logiciel Chromium : scènes courtes,
ombres en résolution modérée, pas de post-traitement lourd. Rendre en
arrière-plan et annoncer le temps mesuré, jamais promis.

## Contrôles avant livraison

1. Frames de début, milieu, fin et chaque transition relues visuellement.
2. Aucune carte ne traverse le sol ni une autre carte pendant les charnières.
3. Texte lisible en muet sur téléphone, zéro débordement.
4. ffprobe : 720x1280, durée et audio conformes au brief.

## Usages prioritaires

- Pub [boulangerie] : la boutique et ses produits se déplient comme un livre
  pop-up, prix en F CFA lisibles, 30 secondes maximum.
- Histoires de Richo : décor de quartier en papier pour un épisode spécial,
  personnage en cartes articulées, jamais de visage photoréaliste promis.
- Exposé INSTI : machine ou atelier en diorama papier qui s'ouvre pièce par
  pièce, libellés français courts, lecture en muet possible.
- Site : hero interactif léger en Canvas 2D si three.js pèse trop sur
  Android d'entrée de gamme ; version statique de repli obligatoire.
