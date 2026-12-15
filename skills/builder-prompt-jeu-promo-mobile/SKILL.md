---
name: builder-prompt-jeu-promo-mobile
description: "Use when: prompting an AI app builder to create a small promotional game or mobile app prototype — one mechanic, score, share loop, prize rules, Expo/phone-frame preview. Not for: full game development (engines, 3D), app-store release engineering, or gambling mechanics."
---

# Prompt builder — jeu promo et app mobile

Un jeu promo (roue, quiz, mémoire, attrape-produit) sert une marque : attirer,
faire jouer 60 secondes, donner une raison de partager ou de venir en
boutique. Le builder sait générer un prototype jouable ; le prompt doit
borner la mécanique, les règles du gain et la boucle de partage, sinon on
obtient un jeu joli sans lien avec l'offre.

## Cadrage d'un jeu promo honnête
- **Une seule mécanique** : tourner, répondre, associer, attraper. Durée
  d'une partie : 30 à 90 secondes, rejouable, difficulté croissante douce.
- **Gain réel et borné** : réduction, produit offert, participation à un
  tirage — avec stock de lots, dates, conditions écrites avant de jouer.
  Jamais de « vous avez gagné » fictif ni de gain impossible à réclamer.
- **Réclamation** : code unique affiché + envoyé sur WhatsApp, vérifiable en
  boutique, expiration claire. Un code par personne et par jour si le lot
  a de la valeur.
- **Anti-triche proportionnée** : score calculé ou vérifié côté serveur pour
  les lots de valeur ; pour un simple coupon, un contrôle léger suffit.
- **Partage** : bouton de partage WhatsApp avec message prêt, sans obliger
  à partager pour jouer (l'obligation dégrade la confiance et peut violer
  les règles des plateformes).

## Gabarit jeu promo
```text
Crée un mini-jeu promo mobile pour {marque} à {ville}.
Mécanique unique : {roue/quiz/mémoire/attrape} en {durée} secondes,
jouable au doigt sur téléphone, sans installation ni compte.
Déroulement : écran d'accueil (règles et lots affichés avant de
jouer), partie, écran résultat avec score, gain éventuel et code
unique, bouton « Recevoir mon code sur WhatsApp », bouton rejouer,
bouton partager. Retour/fermeture visible sur chaque écran.
Lots réels : {lots, quantités, dates, conditions}. Aucun gain fictif :
si les lots du jour sont épuisés, afficher « lots du jour épuisés,
reviens demain » au lieu d'un faux gain.
Design : Brand Kit ci-joint, couleurs de la marque, animations
fluides sans saccade, sons courts désactivables, zéro débordement,
français, aucun filigrane.
Interdits : mécanique d'argent réel, gain garanti trompeur, partage
obligatoire, collecte de données sans usage expliqué.
Vérifie : partie complète sur téléphone, code unique non réutilisable,
lots épuisés gérés proprement, partage WhatsApp correct.
Commence par accueil + partie + résultat, puis validation.
```

## Variante app mobile (prototype)
Pour une app mobile métier (commandes, suivi, catalogue), préciser : écrans
dans un cadre téléphone, navigation par onglets bas (4 maximum), actions
principales au pouce, fonctionnement dégradé hors-ligne (lecture du cache),
et le canal de test (aperçu web mobile ou Expo Go par QR code quand le
builder le propose). Dire explicitement si c'est un prototype de validation
ou une app destinée aux stores : les exigences (comptes développeur, règles
de publication, paiement in-app) ne sont pas les mêmes, et le builder ne doit
pas promettre une publication qu'il ne contrôle pas.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
