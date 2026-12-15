---
name: web-game-audio-spatial-design
description: "Use when designing audio for a web game: Web Audio, spatialization, adaptive music, mixing, unlocking on gesture and asset budgets. Not for podcast or music production."
---

# Web Game Audio Spatial Design

Le son fait la moitié du ressenti d'un jeu, mais le navigateur impose déblocage au geste, budgets de poids et mixage prudent sur haut-parleurs de téléphone.

## Architecture Web Audio

- Un `AudioContext` unique, bus séparés musique/effets/interface avec volumes réglables et mémorisés.
- Déblocage au premier geste utilisateur, reprise propre après interruption (appel, onglet caché).
- Bibliothèque type Howler.js ou Web Audio direct : choisir selon la complexité, pas par habitude.

## Effets et spatialisation

- Sons courts, variations de hauteur/volume pour éviter la répétition mécanique (pas, impacts).
- Spatialisation (`PannerNode`) réservée aux sources importantes ; sur mobile, la stéréo simple suffit souvent.
- Pools de sources pour les sons fréquents, plafond de voix simultanées, priorité aux sons de gameplay.

## Musique adaptative

- Boucles propres (points de boucle testés), couches qui s'ajoutent selon l'intensité (exploration/combat).
- Transitions par fondu synchronisé au tempo quand c'est possible, jamais de coupure brutale.
- Musique jamais indispensable : le jeu reste compréhensible en muet, indices visuels doublés.

## Budgets et droits

- Formats compressés (Opus/MP3 selon support), mono pour les effets, poids total audio dans le budget du jeu.
- Musiques et sons sous licence claire ; aucun titre commercial sans autorisation.

## Exemple / repère concret

```
ctx -> master -> {musicBus, sfxBus, uiBus} -> destination
Déblocage : premier pointerdown -> ctx.resume()
Plafond : 16 voix SFX simultanées, priorité gameplay
```

## Critères de qualité (QA)

- [ ] Aucun son avant le premier geste, aucun plantage si audio refusé.
- [ ] Jeu compréhensible en muet, réglages de volume mémorisés.
- [ ] Boucles musicales sans clic, transitions douces.
- [ ] Poids audio total connu, licences documentées.

## Déroulé pas à pas

1. Cadrer le besoin « Web Game Audio Spatial Design » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
