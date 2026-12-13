---
name: 3d-game-save-progression-systems
description: "Use when implementing save, progression, unlocks and settings persistence for a web game: localStorage, IndexedDB, versioning and cloud sync options. Not for server-side MMO persistence."
---

# 3D Game Save Progression Systems

Une sauvegarde fiable et une progression claire fidélisent plus qu'un niveau supplémentaire. Cette skill couvre persistance locale, versionnage et reprise sans perte.

## Quoi sauvegarder

- Progression (niveaux débloqués, étoiles, meilleur score), réglages, inventaire — jamais l'état complet de la scène.
- Schéma versionné (`version: 3`) avec migrations testées : une mise à jour ne doit pas effacer la partie.
- Sauvegarde aux moments sûrs (fin de niveau, achat, réglage), pas à chaque frame.

## Stockage navigateur

- `localStorage` pour les petites données synchrones ; IndexedDB pour les volumes plus grands ou structurés.
- Gérer quota dépassé et navigation privée : le jeu continue, message honnête si la sauvegarde échoue.
- Sauvegarde de secours (double emplacement) pour survivre à une écriture interrompue.

## Progression et déblocages

- Carte des niveaux avec état clair (verrouillé, disponible, terminé, étoiles) et objectif suivant visible.
- Récompenses prévisibles, pas de mécanique de hasard payante ; aucun achat déguisé en progression.
- Reprise rapide : « Continuer » en un geste depuis l'écran d'accueil.

## Synchronisation optionnelle

- Compte et cloud seulement si le besoin est réel (multi-appareils) : coût serveur et vie privée à assumer.
- Conflits de synchronisation tranchés par règle écrite (plus récente progression gagne, jamais de perte silencieuse).

## Exemple / repère concret

```
save = {version:3, unlocked:7, stars:{1:3,2:2},
        bestScore:12400, settings:{music:0.7,sfx:1}}
localStorage.setItem('game-save-v3', JSON.stringify(save));
```

## Critères de qualité (QA)

- [ ] Mise à jour du jeu sans perte de progression, migration testée.
- [ ] Navigation privée et quota plein : jeu fonctionnel, message clair.
- [ ] Continuer en un geste, objectif suivant toujours visible.
- [ ] Aucune donnée personnelle collectée pour une sauvegarde locale.

## Déroulé pas à pas

1. Cadrer le besoin « 3D Game Save Progression Systems » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
