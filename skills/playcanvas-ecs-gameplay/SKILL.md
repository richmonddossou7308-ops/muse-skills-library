---
name: playcanvas-ecs-gameplay
description: "Use when designing PlayCanvas gameplay with its entity-component system, script attributes, templates and scene hierarchy. Not for generic WebGL rendering or Three.js scenes."
---

# PlayCanvas ECS Gameplay

PlayCanvas repose sur un ECS (entités-composants) et un éditeur visuel en ligne. La qualité du jeu dépend de la discipline des scripts et des attributs exposés, plus que du code brut.

## Modèle ECS

- Une entité = un objet du monde ; les composants (render, rigidbody, collision, script, sound) portent les données.
- Un script = une responsabilité (déplacement, santé, ramassage) ; communiquer par événements `this.app.fire` plutôt que par références croisées.
- Exposer les réglages en attributs de script (`attributes.add`) pour que le level design ajuste sans toucher au code.
- Templates pour les objets répétés (ennemis, collectibles) : une correction se propage à toutes les instances.

## Hiérarchie de scène

- Arborescence lisible : `World / Player / Enemies / Pickups / UI`, noms explicites, aucun `Entity (3)` en production.
- Tags pour retrouver des familles d'objets (`findByTag`) au lieu de parcourir toute la hiérarchie chaque frame.
- Précharger les assets critiques, différer le reste ; surveiller le poids total du build publié.

## Physique et collisions

- Moteur physique intégré (Ammo) : formes simples, groupes de collision, `trigger` pour les zones d'événement.
- Éviter les rigidbodies sur le décor statique ; un seul corps composé vaut mieux que vingt petites boîtes.
- Tester les chutes et les pentes : le contrôleur de personnage doit rester prévisible.

## Coûts et publication

- PlayCanvas : moteur open source (MIT) utilisable en code seul gratuitement ; l'éditeur en ligne a des plans gratuits et payants selon stockage/collaboration — vérifier les limites en vigueur avant de promettre un budget.
- Publication web intégrée ou export du build pour hébergement propre ; vérifier le poids et les requêtes externes du build exporté.

## Exemple / repère concret

```
var Move = pc.createScript('move');
Move.attributes.add('speed',{type:'number',default:6});
Move.prototype.update = function(dt){
  var dir = new pc.Vec3(); // réutiliser un temporaire en production
  if (this.app.keyboard.isPressed(pc.KEY_W)) dir.z -= 1;
  this.entity.translate(dir.normalize().scale(this.speed*dt));
};
```

## Critères de qualité (QA)

- [ ] Aucun script « dieu » : chaque comportement testable isolément dans l'éditeur.
- [ ] Build publié testé sur mobile d'entrée de gamme, poids total connu et affiché.
- [ ] Attributs réglables documentés pour la personne qui règle le niveau.
- [ ] Aucune dépendance cachée à un asset payant ou à un compte tiers.

## Déroulé pas à pas

1. Cadrer le besoin « PlayCanvas ECS Gameplay » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
