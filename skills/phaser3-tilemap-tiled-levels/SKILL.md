# Phaser 3 — tilemaps Tiled

Tiled (éditeur gratuit) exporte du JSON que Phaser charge nativement. La règle d'or : les données de gameplay (spawn, ennemis, triggers) vivent dans les couches d'objets Tiled, pas en dur dans le code.

## Quand l'utiliser

Use when authoring 2D levels in Tiled and loading them in Phaser 3: tilesets, layers, collision by property, object layers for spawns and triggers. Not for hand-drawing levels in code or 3D level editors.

## Méthode

1. Créer la carte à la taille de tuile finale (16/32/48 px) ; exporter en JSON, tuiles embarquées ou tileset externe cohérent avec le chemin chargé.
2. Charger : this.load.tilemapTiledJSON('niveau1', url) + image du tileset ; addTilesetImage(nomDansTiled, cléPhaser) — les deux noms doivent correspondre exactement.
3. Couches nommées par rôle : fond (sans collision), sol (collision), décor (devant), objets. Ne jamais deviner par index.
4. Collision par propriété : dans Tiled, propriété collides=true sur les tuiles pleines ; layer.setCollisionByProperty({collides:true}).
5. Collision sélective : setCollisionBetween pour une plage d'index seulement si le tileset est figé ; préférer les propriétés, robustes aux réordonnancements.
6. Couche d'objets : points spawn/ennemi/pièce/checkpoint avec propriétés custom (type, patrouille, valeur) lus via map.getObjectLayer('objets').objects.
7. Triggers : rectangles d'objets convertis en zones Phaser (this.add.zone + physics overlap) pour fin de niveau, dialogues, pièges.
8. Parallaxe : couches de fond avec setScrollFactor(0.3/0.6) et répétition si la carte est plus large que l'écran.
9. Caméra bornée : setBounds(0,0,map.widthInPixels,map.heightInPixels) et physics.world.setBounds identiques.
10. Performance : cull des tuiles hors écran géré par Phaser ; éviter les cartes géantes en une seule couche, découper en zones chargées à la demande si > ~200x200 tuiles.
11. Validation automatique : script qui vérifie spawn présent, sortie présente, aucune tuile de collision orpheline, avant publication du niveau.
12. Versionner les .tmx sources à côté des JSON exportés ; régénérer l'export à chaque modification, jamais éditer le JSON à la main.

## Exemple — Lecture des objets

```js
const map=this.make.tilemap({key:'niveau1'});
const tiles=map.addTilesetImage('tileset','tilesImg');
const sol=map.createLayer('sol',tiles,0,0);
sol.setCollisionByProperty({collides:true});
this.physics.add.collider(this.player,sol);
for(const o of map.getObjectLayer('objets').objects){
  if(o.name==='spawn') this.player.setPosition(o.x,o.y);
}
```

## Pièges fréquents

- Nom du tileset dans Tiled différent de addTilesetImage : carte invisible sans erreur claire.
- Collision sur la couche décor : murs invisibles frustrants.
- Coordonnées d'objets Tiled (origine haut-gauche) confondues avec le centre Phaser.
- Éditer le JSON exporté puis réexporter depuis Tiled : modifications perdues.
- Une seule carte immense : chargement lent et mémoire mobile saturée.

## Critères de validation (QA)

- [ ] Spawn, ennemis et sortie viennent de Tiled, zéro coordonnée en dur.
- [ ] Le joueur ne traverse ni sol ni murs, y compris aux coins de tuiles.
- [ ] Caméra jamais hors carte, parallaxe sans trou visible.
- [ ] Ajouter un niveau = nouveau JSON + entrée de menu, aucun code nouveau.
- [ ] Validation de carte verte avant livraison.

## Livrable attendu

Un résultat jouable/testable accompagné des mesures de la section QA, des paramètres choisis et de leurs raisons. Signaler honnêtement ce qui n'a pas pu être testé (appareil, réseau, navigateur) plutôt que de l'affirmer.

## Journal de réglage à tenir

- Noter chaque paramètre modifié, sa valeur avant/après et l'effet observé.
- Ne changer qu'un paramètre à la fois entre deux tests comparables.
- Conserver les captures ou mesures qui justifient le réglage final.
- Revenir en arrière si une mesure se dégrade, même si l'intuition dit le contraire.
- Dater les décisions pour pouvoir expliquer le choix plus tard.

## Avant de livrer

- Relire la demande initiale et cocher chaque exigence une par une.
- Tester le parcours complet depuis un état vierge (cache vidé, première visite).
- Vérifier le comportement en cas d'erreur : asset manquant, connexion coupée, écran tourné.
- Confirmer qu'aucun compte, paiement ou service externe n'est requis sans accord explicite.
- Résumer en quelques lignes : ce qui est fait, ce qui est mesuré, ce qui reste incertain.
