---
name: sdf-glass-micro-interactions-lisibles
description: "Use when: concevoir ou évaluer une micro-interaction verre liquide par champ de distance signé 2D (SDF, smin, marching squares, contour SVG) qui fusionne, déploie ou morphose des capsules/cartes — notification stack, chips fusionnées, palette de commandes, état de réflexion IA. Not for: glassmorphism classique par backdrop-filter (glassmorphism), Liquid Glass iOS natif (liquid-glass-design), shaders WebGL/raymarching, ni verre fumé sombre illisible sur un site de vente."
---

# SDF glass : micro-interactions liquides lisibles

Technique distincte du glassmorphism CSS : la forme n'est pas un
rectangle flouté, c'est un **contour calculé**. On définit des
primitives (cercle, capsule, rectangle arrondi) par leur distance
signée, on les fusionne avec un minimum lissé (`smin`, paramètre `k`
qui règle la viscosité du pont liquide), puis on extrait le contour
par marching squares sur une grille, rendu en chemin SVG. Des ressorts
animent positions et `k` ; le pont entre deux formes naît et se rompt
comme un liquide. Zéro dépendance possible en JS vanilla.

## Quand ça vaut le coût — et quand non

Le SDF paie quand la **fusion/déploiement est le sens** : une pastille
d'alertes qui se déploie en cartes, des chips de filtre sélectionnées
qui se rejoignent, une touche de commande qui s'épanouit en palette,
un état « réflexion » qui se fracture puis se recoalesce. Il ne paie
pas pour décorer un bouton ordinaire : un `transform`/`opacity` CSS
fait le même travail pour une fraction du coût.

## Coût réel, à mesurer avant adoption

- La grille est évaluée **par image** : une zone de 300×200 px en
  double résolution, c'est environ 240 000 évaluations de distance
  par image, chacune combinant plusieurs primitives. À 60 img/s,
  plus de 14 millions d'évaluations par seconde sur le fil principal.
- Le chemin SVG est reconstruit à chaque image : peinture et
  composition suivent. Sur Android bas de gamme, c'est jank, batterie
  et chaleur — l'inverse de la fluidité exigée sur les sites de vente.
- « 60 FPS » annoncé par un auteur n'est pas une mesure : exiger un
  test sur vrai téléphone d'entrée de gamme, fps et tâches longues
  mesurés, avant toute mise en production.
- Réductions obligatoires : grille à résolution simple ou adaptative
  selon l'appareil, zone de calcul bornée au composant, pause hors
  écran et onglet caché (`IntersectionObserver`, `visibilitychange`),
  arrêt net de la boucle au repos, un seul composant SDF signature
  par page, budget JS compté comme les autres effets.

## Règles [nom] : blanc/beige lisible, jamais fumé illisible

- Le verre fumé sombre sur fond noir est une esthétique de démo.
  Sur [boulangerie], concours, ClientPlus, Richo, VendPlus : fond blanc
  ou beige clair, verre givré clair, texte foncé, contraste mesuré
  (4,5:1 minimum pour le texte), un seul accent de couleur.
- `backdrop-filter` plein écran reste proscrit sur mobile : le SDF
  donne la forme, un remplissage clair semi-opaque et une bordure
  nette donnent la lisibilité, sans flou coûteux derrière.
- Cibles tactiles 44 px minimum, y compris pendant le morphing :
  les chips fusionnées gardent des zones et des libellés séparés et
  identifiables, l'état sélectionné ne repose jamais sur la seule
  couleur ni sur la seule forme.
- Clavier et lecteur d'écran : vrai `<button>` ou rôle équivalent,
  focus visible, `aria-expanded`/`aria-pressed` selon le cas, statut
  annoncé en `aria-live` pour les états type réflexion/timer. Le
  drag (molette rotative) a toujours une alternative clavier et
  boutons +/−.
- `prefers-reduced-motion` : état final immédiat, sans déploiement
  liquide ni boucle ; le contenu reste complet et utilisable sans JS.
- Jamais sur le chemin d'achat : bouton WhatsApp, prix, panier et
  paiement ne morphosent pas, ne se cachent pas, ne retardent pas.

## Correspondances utiles

- Pastille d'alertes déployable : notifications Richo/ClientPlus,
  en verre clair, texte français budgété sans débordement.
- Chips qui fusionnent : filtres catalogue seulement si la sélection
  reste lisible et réversible au doigt, sinon chips classiques.
- Palette de commandes épanouie : Richo/ClientPlus bureau, recherche
  clavier d'abord, l'épanouissement en bonus.
- Orbes de réflexion : état d'attente Richo, un seul effet signature,
  libellé de statut réel, jamais de faux progrès.
- Sablier/minuteur, pipette couleur, lecteur vinyle : concours,
  choix de thème, studio chanson — cas par cas, jamais par défaut.

## Droits

Les packs de démos tiers de ce type sont souvent publiés sans licence
écrite : page publique et prompts affichés ne valent pas autorisation
de copier le code ni de redistribuer les fichiers. Réimplémenter la
méthode (primitives, `smin`, marching squares sont des mathématiques
publiques anciennes) dans du code original, identité visuelle propre,
et ne jamais reprendre noms, textes ou réglages d'un pack tiers.
