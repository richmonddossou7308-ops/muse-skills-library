# Phaser 3 — architecture de scènes

Phaser 3 organise un jeu en scènes autonomes gérées par le Scene Manager : chaque scène a son cycle init/preload/create/update et peut tourner en parallèle (HUD par-dessus le jeu). Bien découper dès le départ évite l'état global ingérable et les fuites d'écouteurs au restart.

## Quand l'utiliser

Use when structuring a Phaser 3 web game into Boot, Preload, Menu, Game and HUD scenes with data passing, scene sleep/wake and clean restart. Not for PixiJS rendering, 3D engines, or native mobile builds.

## Méthode

1. Boot : charger uniquement la barre de progression et les polices, puis lancer Preload. Ne jamais charger tout le jeu dans Boot.
2. Preload : charger atlas, audio et tilemaps avec this.load.on('progress') pour la barre ; gérer 'loaderror' avec un asset de secours visible, pas un écran noir.
3. Menu : boutons, choix du niveau, lecture du meilleur score (localStorage versionné). Aucune logique de gameplay ici.
4. Game : monde, joueur, ennemis, caméra. Recevoir le niveau via init(data) — jamais via une variable globale modifiée par le menu.
5. HUD en scène parallèle : this.scene.launch('HUD', {score}) ; communiquer par événements (this.events.emit / registry) plutôt qu'en fouillant les objets de l'autre scène.
6. Pause : scene.pause('Game') + scene.launch('Pause') ; reprise par scene.resume. Tester que update() du jeu s'arrête bien et que le son se coupe.
7. Restart propre : scene.restart({level}) doit tout reconstruire ; retirer les écouteurs globaux dans l'événement SHUTDOWN, sinon ils se doublent à chaque partie.
8. État partagé minimal : this.registry pour score/volume/langue, avec des clés préfixées ; tout le reste vit dans la scène qui le possède.
9. Config : type Phaser.AUTO, scale mode FIT + autoCenter, parent explicite, fps target 60, désactiver le menu contextuel sur le canvas.
10. Découpage fichiers : scenes/, entities/, systems/, data/ (niveaux JSON). Une scène = un fichier, < 400 lignes visées.
11. Chargement paresseux : charger les assets du niveau 2 pendant le menu ou la fin du niveau 1 (load en arrière-plan), pas tout au démarrage sur mobile.
12. Versionner la sauvegarde : clé 'jeu_save_v1', migration si le format change, valeur par défaut si JSON corrompu.

## Exemple — Passage de données et HUD parallèle

```js
// Menu -> Game
this.scene.start('Game', { level: 2, skin: 'rouge' });
// Game.init(data){ this.level = data.level; }
// Game.create(){ this.scene.launch('HUD');
//   this.registry.set('score', 0); }
// HUD.create(){ this.registry.events.on('changedata-score',
//   (p,k,v)=> this.scoreText.setText(v)); }
```

## Pièges fréquents

- Écouteurs registry jamais retirés : le score se met à jour 3 fois après 3 restarts.
- Tout charger dans Preload : 8 Mo avant le premier écran, abandon sur 3G.
- HUD qui lit directement les sprites du Game : couplage fragile dès qu'on renomme un objet.
- scene.start au lieu de pause pour le menu pause : la partie est perdue.
- Oublier SHUTDOWN : timers et tweens fantômes qui survivent au restart.

## Critères de validation (QA)

- [ ] Boot->Preload->Menu->Game->Pause->reprise->restart enchaînés sans erreur console.
- [ ] Après 5 restarts, un seul écouteur actif par événement (vérifier au compteur).
- [ ] Le HUD reste lisible et à jour pendant que Game est en pause puis repris.
- [ ] Premier écran interactif < 3 s sur connexion 3G simulée.
- [ ] Sauvegarde corrompue simulée : le jeu démarre avec les valeurs par défaut.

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
