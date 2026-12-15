---
name: webgl-low-end-mobile-performance
description: "Use when a WebGL game or 3D experience must run on entry-level Android phones: frame budget, draw calls, fill rate, thermal throttling and quality scaling. Not for desktop-only 3D showcases."
---

# WebGL Low-End Mobile Performance

Le public réel joue souvent sur des téléphones Android d'entrée de gamme : GPU faible, mémoire partagée, chauffe rapide. Cette skill donne des budgets chiffrés et une stratégie de dégradation gracieuse.

## Budgets de départ

- Viser 30 fps stables plutôt que 60 fps qui s'effondrent après deux minutes de chauffe.
- Draw calls : quelques dizaines à ~100 maximum ; triangles visibles : ordre de 100k–300k selon le GPU, à mesurer.
- Résolution de rendu plafonnée (ex. pixel ratio ≤ 1,5, voire 1) : le fill rate est le premier mur sur mobile.
- Textures : atlas, tailles puissances de deux, compression GPU (KTX2/ETC2/ASTC) quand le pipeline le permet.

## Réduire le travail GPU

- Instances pour tout élément répété ; fusionner le décor statique par matériau.
- Une seule lumière directionnelle avec ombres basse résolution, ou ombres « blob » pour les personnages.
- Éviter transparences empilées, reflets temps réel et post-traitement plein écran sur le palier bas.
- Culling par frustum toujours actif, distance d'affichage et brouillard pour masquer la limite.

## Réduire le travail CPU

- Aucune allocation dans la boucle chaude ; pools pour projectiles, particules, sons.
- Physique simplifiée : formes primitives, pas de corps pour le décor, mise en sommeil agressive.
- IA et animations mises à jour à fréquence réduite quand l'objet est loin ou hors champ.

## Qualité adaptative

- Mesurer le temps de frame moyen sur 60 frames ; descendre de palier (résolution, ombres, particules) sans à-coup visible.
- Remonter de palier seulement après une marge durable, pour éviter les oscillations.
- Réglage manuel « Qualité : Auto/Basse/Haute » dans les options, choix mémorisé.
- Tester sur un vrai appareil modeste, batterie à 50 %, luminosité forte, après 5 minutes de jeu (chauffe).

## Exemple / repère concret

```
const tiers=[{dpr:1,shadows:false,particles:200},
             {dpr:1.5,shadows:true,particles:600}];
// descendre de palier si frame moyenne > 24 ms sur 60 frames
if (avgFrameMs>24 && tier>0) applyTier(--tier);
```

## Critères de qualité (QA)

- [ ] 30 fps tenus 10 minutes sur l'appareil modeste de référence, sans effondrement thermique.
- [ ] Temps de chargement et poids total mesurés en 4G réelle.
- [ ] Palier bas encore beau : direction artistique pensée pour lui, pas un mode punition.
- [ ] Aucun texte illisible ni bouton trop petit à résolution réduite.

## Déroulé pas à pas

1. Cadrer le besoin « WebGL Low-End Mobile Performance » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
