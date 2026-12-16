---
name: loader-pleine-largeur-pull-refresh-objet-metier
description: Concevoir un loader pull-to-refresh pleine largeur en objet du métier (tirage, tension, boucle de chargement, verrouillage de fin) pour une app ou PWA, sans casser le geste natif du navigateur. Use when [nom] demande un loader de rafraîchissement original, un pull-to-refresh thématique, ou une micro-interaction de chargement signature pour Richo, ClientPlus, [boulangerie], concours ou VendPlus. Not for un simple spinner ou skeleton (microinteractions), ni la mécanique gestuelle générale (gestures), ni un loader vidéo.
---

# Loader pleine largeur pull-to-refresh, objet du métier

Méthode originale, inspirée du principe public des loaders pleine largeur
en objets réels (Zerowing, vol. 4, lu le 15 déc. 2026) : aucun code,
aucun prompt et aucun visuel tiers n'est copié, la licence des fichiers
proposés n'étant pas publiée sur la page. On réécrit tout en code propre.

## Le principe en une phrase

Le haut de l'écran devient, le temps du tirage, un objet du métier de
l'app qui réagit au doigt, travaille pendant le chargement, puis se
verrouille nettement quand les données fraîches arrivent. Un seul objet,
toute la largeur, zéro bannière décorative.

## Quand l'utiliser, quand s'abstenir

- Oui : liste qui se rafraîchit souvent (commandes, candidats, produits,
  conversations), app installée ou PWA, identité forte à faire sentir.
- Non : page de vente ou de paiement où chaque milliseconde compte
  ([boulangerie] catalogue, checkout concours) ; là, contenu immédiat,
  skeleton discret, bouton d'achat ou d'inscription jamais retardé.
- Non : si le rafraîchissement est rare ou si les données arrivent en
  moins de 300 ms ; un loader signature pour rien devient du bruit.

## Anatomie en quatre temps

1. **Tirage (doigt posé)** : l'objet se révèle proportionnellement à la
   tension, de 0 au seuil. Le mouvement suit le doigt 1:1, sans easing
   ni ressort pendant le suivi (voir skill gestures). Un détail tremble
   ou se tend après le seuil pour dire « relâche, ça part ».
2. **Seuil franchi** : signal sans ambiguïté, visuel d'abord ; son ou
   vibration seulement si l'utilisateur les a activés, jamais par défaut
   sur le web.
3. **Chargement (boucle)** : l'objet travaille en boucle continue et
   lisible, pas un spinner déguisé. La boucle dure aussi longtemps que
   la vraie requête ; jamais de faux délai ajouté pour « montrer »
   l'animation.
4. **Verrouillage de fin** : geste de clôture net (clic, tampon, niveau
   centré, fusion), puis arrivée du contenu frais, idéalement avec un
   léger ressort et sans saut de mise en page (anti-CLS).

## Choisir l'objet : le métier, pas le catalogue

- L'objet vient du métier de l'écran : ticket de commande pour un POS ou
  [boulangerie], niveau à bulle pour un outil de mesure, dos de livres pour
  une lecture, graphe de commits pour un outil développeur.
- Un objet par app, pas un catalogue de huit : la signature perd son
  sens si chaque écran change de jouet.
- Texte éventuel dans l'objet : français court, budgété en caractères,
  jamais de prix, de nom ou de chiffre inventé ; un statut réel
  (« À jour », heure réelle) vaut mieux qu'un slogan.
- Couleurs : blanc/beige et glass lisible chez [nom], un accent ;
  pas de dégradé violet par défaut, pas de halo décoratif.

## Ne pas casser le geste natif du navigateur

- Sur le web mobile, tirer vers le bas déclenche aussi le
  pull-to-refresh natif de Chrome Android et le rebond Safari. Deux
  gestes en concurrence = double rechargement ou page qui saute.
- Décider explicitement : soit on laisse le natif faire le travail et
  on ne dessine rien, soit on prend la main dans la zone de liste avec
  `overscroll-behavior-y: contain` sur le conteneur scrollable et une
  gestion tactile bornée à cette zone.
- Ne jamais bloquer le scroll global de la page pour un loader :
  en-tête, CTA WhatsApp et navigation restent utilisables.
- Tester sur vrai Android bas de gamme : geste lent, geste rapide,
  tirage annulé avant seuil, second tirage pendant le chargement,
  retour arrière pendant la boucle. Le verdict du vrai téléphone prime.

## Performance et accessibilité, non négociables

- Animation en `transform` et `opacity` uniquement ; SVG léger ou DOM
  borné (dizaines d'éléments, pas des centaines). Les effets de flou
  plein écran et les filtres SVG animés coûtent cher sur Android
  d'entrée de gamme : les mesurer ou les retirer.
- Budget JS : le loader vit dans le budget motion de la page
  (≤ 55 Ko gzip page de vente, ≤ 70 Ko page de présentation) ; chargé
  seulement là où la liste existe, jamais sur tout le site.
- `prefers-reduced-motion` : pas de tremblement, pas de boucle
  décorative ; indicateur statique ou fondu court, contenu visible
  immédiatement. Le suivi du doigt reste, c'est l'utilisateur qui
  produit le mouvement.
- Le chargement est annoncé aux lecteurs d'écran (`aria-busy`,
  statut poli « Mise à jour… » puis « À jour ») ; le loader n'est
  jamais la seule source d'information.
- Échec réseau : l'objet dit l'échec honnêtement et propose de
  réessayer ; jamais un verrouillage de succès sur des données
  périmées présentées comme fraîches.

## États à spécifier avant de coder

Repos, tirage sous le seuil, seuil franchi, chargement, succès,
échec, annulation, reduced-motion, liste vide. Pour chaque état :
ce que l'objet montre, ce que le texte dit, ce qui se passe si
l'utilisateur tire encore. Si un état n'est pas spécifié, il sera
improvisé en production.

## Vérification avant livraison

- Mesurer : poids JS ajouté, images par seconde pendant le tirage sur
  téléphone réel, CLS à l'arrivée du contenu, débordement 320–1440 px.
- Rejouer les quatre temps en ralenti pour inspecter les raccords,
  puis à vitesse réelle pour juger le ressenti.
- Confirmer qu'aucun rechargement natif ne se déclenche en plus du
  rafraîchissement applicatif, et qu'un tirage annulé ne lance aucune
  requête.
- Journaliser avant/après comme pour les passes quotidiennes des sites.
