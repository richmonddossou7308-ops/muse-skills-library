---
name: lightweight-multiplayer-websocket-games
description: "Use when adding light real-time multiplayer to a web game over WebSocket: rooms, state sync, interpolation, reconnection and server costs. Not for turn-based REST games or large MMO architecture."
---

# Lightweight Multiplayer WebSocket Games

Un multijoueur léger (2–16 joueurs, salons courts) est faisable avec un serveur WebSocket autoritaire simple. Cette skill cadre le protocole, la latence et les coûts sans sur-ingénierie.

## Architecture

- Serveur autoritaire : il simule, les clients envoient des intentions (direction, action), jamais des positions finales.
- Salons (rooms) éphémères avec code d'invitation ; état du salon sérialisé, jetable à la fin de partie.
- Frameworks possibles : Colyseus (Node, état synchronisé) ou WebSocket brut + protocole maison pour les très petits jeux.
- Hébergement : petit serveur Node sur un VPS/plateforme à faible coût ; estimer bande passante et connexions simultanées avant de promettre « gratuit ».

## Synchronisation

- Tick serveur fixe (ex. 10–20 Hz pour un jeu léger), envoi de deltas plutôt que l'état complet.
- Interpolation côté client entre deux états reçus ; extrapolation courte et bornée en cas de perte.
- Prédiction locale du joueur local + réconciliation douce pour masquer la latence.
- Messages compacts : identifiants courts, nombres quantifiés, pas de JSON verbeux à 60 Hz.

## Robustesse

- Reconnexion avec reprise de session (jeton de salon), état renvoyé proprement, pas de double avatar.
- Validation serveur de toutes les entrées : vitesse max, cadence d'action, limites du monde (anti-triche de base).
- Gestion des départs : IA de remplacement ou fin de manche propre, jamais de partie bloquée.
- Tests en conditions réelles : 4G, latence simulée 150 ms, perte de paquets.

## Coûts honnêtes

- Un serveur temps réel n'est pas « gratuit » à l'échelle : petit VPS ou offre managée, coût mensuel à chiffrer selon joueurs simultanés.
- Pas de compte joueur obligatoire pour une partie entre amis : pseudo + code de salon suffisent.

## Exemple / repère concret

```
// Intention client -> serveur (jamais une position finale)
ws.send(JSON.stringify({t:'input',dx:1,dz:0,seq:42}));
// Serveur : valide, simule au tick, diffuse les deltas
// Client : interpole entre les deux derniers états reçus
```

## Critères de qualité (QA)

- [ ] Partie fluide à 150 ms de latence simulée, aucun téléport visible.
- [ ] Reconnexion testée en coupant le réseau 10 s en pleine partie.
- [ ] Impossible de tricher en envoyant une position ou une vitesse absurde.
- [ ] Coût serveur mensuel estimé par écrit selon le nombre de joueurs.

## Déroulé pas à pas

1. Cadrer le besoin « Lightweight Multiplayer WebSocket Games » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
