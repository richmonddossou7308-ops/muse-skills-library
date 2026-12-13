---
name: 3d-game-camera-touch-controls
description: "Use when designing mobile controls for a 3D web game: virtual joystick, camera drag, buttons, multi-touch and accessibility. Not for desktop mouse/keyboard-only games."
---

# 3D Game Camera Touch Controls

Sur mobile, les contrôles sont le jeu : joystick virtuel, caméra au doigt, boutons atteignables au pouce. Cette skill évite les interfaces pensées pour souris puis réduites.

## Schéma de contrôle

- Joystick virtuel flottant (apparaît sous le pouce) à gauche, caméra par glissement à droite, boutons d'action en bas à droite.
- Zones mortes et courbe de réponse du joystick : petits mouvements = marche lente, pas de départ brutal.
- Multi-touch réel : avancer + tourner la caméra + sauter simultanément, testé sur appareil.
- Retour visuel immédiat : joystick qui suit le doigt, bouton qui s'enfonce, vibration légère optionnelle.

## Caméra

- Sensibilité réglable, inversion Y optionnelle, recentrage doux derrière le personnage en course.
- Éviter les rotations qui donnent le mal des transports : accélérations douces, pas de roulis.
- Champ de vision adapté au format portrait/paysage ; verrouiller l'orientation si le jeu l'exige et le dire clairement.

## Interface tactile

- Cibles ≥ 44 px, marges de sécurité (encoche, barre gestuelle), aucun bouton collé au bord.
- HUD minimal pendant l'action : santé, score, pause — le reste dans les menus.
- Ne jamais exiger de précision de souris : visée assistée, zones d'interaction généreuses.

## Accessibilité et options

- Taille des boutons réglable, mode gaucher (inversion des côtés), réduction des effets de caméra.
- Clavier/souris et manette en bonus sur desktop, sans dégrader le tactile.

## Exemple / repère concret

```
Gauche : joystick flottant (zone morte 12 %)
Droite : glisser = caméra | boutons Saut/Action au pouce
Multi-touch : 3 pointeurs simultanés minimum testés
```

## Critères de qualité (QA)

- [ ] Jouable à une main pour les actions de base, deux pouces pour le reste.
- [ ] Aucun geste navigateur parasite (zoom, défilement) pendant le jeu.
- [ ] Options gaucher/sensibilité présentes et mémorisées.
- [ ] Testé sur petit écran Android et grand iPhone.

## Déroulé pas à pas

1. Cadrer le besoin « 3D Game Camera Touch Controls » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
