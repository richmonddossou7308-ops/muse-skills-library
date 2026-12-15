---
name: threejs-game-architecture
description: "Use when structuring a complete Three.js browser game: game loop, states, scenes, entities, input, HUD and asset loading. Not for a single decorative 3D hero or React Three Fiber component work."
---

# Three.js Game Architecture

Three.js est un moteur de rendu, pas un moteur de jeu complet : boucle, états, collisions, sauvegarde et interface restent à concevoir. Cette skill impose une architecture sobre, testable et adaptée au web mobile.

## Découpage recommandé

- `core/` : boucle à pas fixe, horloge, gestionnaire d'états (menu, jeu, pause, fin), bus d'événements typé.
- `world/` : scène, caméra, lumières, niveau ; un seul `WebGLRenderer`, réutilisé entre les écrans.
- `entities/` : joueur, ennemis, collectibles ; chaque entité expose `update(dt)`, `dispose()` et un état sérialisable.
- `systems/` : entrée clavier/tactile, audio, particules, caméra ; aucun système ne modifie directement le DOM du HUD.
- `ui/` : HUD en HTML/CSS par-dessus le canvas (plus net, accessible, moins coûteux qu'un texte 3D).
- `assets/` : manifeste versionné des modèles/textures/sons avec tailles, pour piloter le préchargement.

## Boucle de jeu

- Pas de simulation fixe (ex. 1/60 s) avec accumulateur, rendu interpolé : la physique ne dépend pas du taux de rafraîchissement.
- Plafonner `dt` (ex. 0,1 s max) pour éviter la spirale après un onglet en arrière-plan ; écouter `visibilitychange` pour mettre en pause.
- Séparer `update` (logique) et `render` ; ne jamais allouer de `Vector3` dans la boucle chaude, réutiliser des temporaires.
- Budget par frame sur mobile d'entrée de gamme : viser 16,7 ms, mesurer avec `renderer.info` (draw calls, triangles).

## États et transitions

- Machine à états explicite : `boot → loading → menu → playing → paused → gameover`, transitions journalisées en développement.
- Chaque état possède `enter/exit` : libération des écouteurs, des géométries et des textures propres à l'état.
- Le score et la progression vivent dans un objet d'état unique, jamais dispersés dans les meshes.
- Redémarrer une partie doit réinitialiser l'état sans recharger la page ni fuiter de mémoire GPU.

## Chargement d'assets

- Écran de chargement réel : progression du `LoadingManager`, pas une barre factice ; premier niveau jouable avant le reste.
- Charger en différé les niveaux suivants pendant le jeu (préchargement silencieux, priorité basse).
- En cas d'échec réseau : réessai borné, message clair, mode dégradé (textures basse résolution) plutôt qu'écran noir.

## Exemple / repère concret

```
const STEP=1/60; let acc=0,last=performance.now();
function frame(now){requestAnimationFrame(frame);
 acc+=Math.min((now-last)/1000,0.1); last=now;
 while(acc>=STEP){state.update(STEP); acc-=STEP;}
 renderer.render(scene,camera);}
```

## Critères de qualité (QA)

- [ ] 60 fps stables sur un téléphone Android d'entrée de gamme, pas seulement sur le poste de développement.
- [ ] Aucune fuite : `renderer.info.memory` stable après 5 redémarrages de partie.
- [ ] Pause automatique quand l'onglet passe en arrière-plan, reprise sans saut de physique.
- [ ] HUD lisible en plein soleil, zones tactiles ≥ 44 px, aucun texte 3D pour les informations critiques.

## Déroulé pas à pas

1. Cadrer le besoin « Three.js Game Architecture » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
