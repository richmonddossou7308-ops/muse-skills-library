---
name: itch-io-web-game-publishing
description: "Use when publishing a browser game on itch.io: HTML5 embed settings, page presentation, pricing, analytics and updates. Not for Steam or mobile store publishing."
---

# itch.io Web Game Publishing

itch.io est la voie la plus simple pour publier un jeu web : page, hébergement du build HTML5, paiements optionnels. Cette skill couvre la publication propre et ses conditions réelles.

## Préparer le build

- Build HTML5 autonome (index.html à la racine du zip), chemins relatifs, aucun appel à un serveur local.
- Dimensions d'embed adaptées (ex. 960×540 ou plein écran), bouton plein écran activé, tactile testé.
- Poids raisonnable et écran de chargement : la page itch.io ne doit pas sembler cassée pendant le téléchargement.
- Sauvegarde navigateur testée dans l'iframe itch.io (contexte différent du test local).

## Page du jeu

- Titre, accroche en une phrase, captures réelles du jeu, GIF/vidéo courte de gameplay.
- Description : comment jouer (contrôles), durée, plateformes, crédits et licences des assets.
- Étiquettes et genre justes pour la découvrabilité ; devlog pour les mises à jour.

## Prix et revenus honnêtes

- Gratuit, prix fixe ou « payez ce que vous voulez » ; itch.io prélève une part par défaut (10 %, ajustable par le créateur) plus les frais de paiement — vérifier les conditions en vigueur.
- Compte créateur et coordonnées de paiement requis pour vendre ; un jeu gratuit n'exige aucun paiement du joueur.
- Aucune promesse de revenus : la visibilité dépend de la page, des jams et de la promotion externe.

## Après publication

- Tester la page publique en navigation privée, sur mobile, depuis un lien partagé.
- Suivre vues/téléchargements, corriger vite les bugs bloquants, journal des versions.
- Participer à une game jam adaptée peut apporter les premiers joueurs et retours.

## Exemple / repère concret

```
zip du build : index.html à la racine, assets en chemins relatifs
Page : accroche + captures réelles + contrôles + crédits
Test : navigation privée + mobile + lien partagé
```

## Critères de qualité (QA)

- [ ] Jeu jouable depuis la page publique, plein écran et tactile OK.
- [ ] Captures et description fidèles au jeu livré, crédits complets.
- [ ] Conditions de revenu itch.io vérifiées à la date de publication.
- [ ] Aucun asset sans licence, aucune musique non autorisée.

## Déroulé pas à pas

1. Cadrer le besoin « itch.io Web Game Publishing » : public, appareils cibles, durée de session, budget de poids et de chargement.
2. Prototyper la mécanique ou le système central en version grise, sans assets définitifs, et le faire tester.
3. Mesurer sur l'appareil modeste de référence : fps, mémoire, temps de chargement, avant d'ajouter du contenu.
4. Produire les assets au budget fixé (triangles, textures, audio) et les valider un par un.
5. Brancher l'interface, les réglages et la sauvegarde ; vérifier tactile, clavier et reprise après interruption.
6. Tester en conditions réelles : 4G, luminosité forte, batterie faible, navigation privée si le web est visé.
7. Corriger les blocages d'abord (plantage, perte de progression, contrôle injouable), le polish ensuite.
8. Publier une version datée avec journal des changements et moyen de retour utilisateur.

## Erreurs fréquentes à éviter

- Concevoir sur poste puissant puis découvrir les limites mobiles à la fin.
- Ajouter du contenu avant que la boucle principale soit amusante et stable.
- Promettre un coût, une plateforme ou un délai sans vérifier les conditions en vigueur.
- Négliger le premier écran : si l'utilisateur ne comprend pas en quelques secondes, il part.
- Oublier la pause, la reprise et la sauvegarde dans les tests.
- Copier des assets, musiques ou textes sans licence claire.

## Livrables attendus

- Build jouable testé sur l'appareil cible, avec poids total et temps de chargement mesurés.
- Liste des réglages qualité et de leur effet, choix par défaut justifié.
- Crédits et licences des assets, coûts de plateforme écrits honnêtement.
- Journal des versions et liste des limites connues, sans les cacher.

## Limites honnêtes

- Vérifier les conditions, prix et limites des plateformes à la date du projet : ils évoluent.
- Tester sur un vrai téléphone Android d'entrée de gamme et sur réseau 4G, pas seulement en émulateur.
- Aucun compte, paiement ou publication sans l'accord explicite de l'utilisateur.
- Pas de mécanique de jeu d'argent ni de promesse de gain ou de viralité.
