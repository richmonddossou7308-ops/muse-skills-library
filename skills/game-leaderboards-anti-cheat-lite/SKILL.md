---
name: game-leaderboards-anti-cheat-lite
description: "Use when adding leaderboards and scores to a web or promo game with basic anti-cheat: signed submissions, rate limits, seasons and privacy. Not for gambling or cash-prize contests requiring certified fairness."
---

# Game Leaderboards Anti-Cheat Lite

Un classement motive la rejouabilité, mais un score envoyé par le navigateur peut être falsifié. Cette skill donne un niveau de protection proportionné à un jeu web ou promo, sans promettre l'inviolable.

## Modèle de données

- Score = joueur (pseudo ou identifiant anonyme), valeur, niveau/mode, date, version du jeu.
- Classements par période (jour, semaine, saison) pour que les nouveaux joueurs aient une chance.
- Pagination et rang du joueur courant calculés côté serveur, jamais en téléchargeant tout le classement.

## Anti-triche proportionnée

- Le serveur recalcule ou borne le score : durée de partie minimale, plafond théorique, cohérence des événements envoyés.
- Jeton de session de partie délivré au départ, score accepté une seule fois par session, horodatage serveur.
- Limitation de débit par IP/identifiant, détection des scores impossibles, quarantaine manuelle des suspects.
- Pour un jeu promo avec lots : règles écrites, vérification manuelle des gagnants, aucun tirage présenté comme certifié s'il ne l'est pas. Pas de jeu d'argent.

## Expérience joueur

- Afficher le rang et l'écart avec le joueur juste au-dessus : objectif proche et motivant.
- Pseudo choisi par le joueur, filtré (profanités), aucun e-mail affiché publiquement.
- Mode hors ligne : score local conservé, synchronisé au retour du réseau sans doublon.

## Vie privée et coûts

- Données minimales : pas de compte obligatoire pour un classement de jeu promo, consentement si e-mail collecté.
- Petite base hébergée (offre gratuite limitée ou petit serveur) : chiffrer selon le trafic attendu, sauvegardes prévues.

## Exemple / repère concret

```
POST /scores  {sessionToken, score, eventsDigest}
// Serveur : session valide ? durée plausible ?
// score <= plafond théorique ? -> enregistrer, sinon quarantaine
```

## Critères de qualité (QA)

- [ ] Score falsifié manuellement rejeté ou mis en quarantaine, testé.
- [ ] Classement hebdomadaire repart à zéro sans perdre l'historique.
- [ ] Aucune donnée personnelle affichée publiquement.
- [ ] Règles du concours promo écrites avant le lancement, lots et dates clairs.

## Déroulé pas à pas

1. Cadrer le besoin « Game Leaderboards Anti-Cheat Lite » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
