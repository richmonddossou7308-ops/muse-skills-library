# Phaser 3 — plateforme Arcade Physics

Arcade Physics est le moteur AABB rapide de Phaser : parfait pour un platformer 2D. Le game feel vient de réglages fins (coyote time, buffer de saut, hauteur variable) plus que de la physique brute.

## Quand l'utiliser

Use when building a 2D platformer with Phaser Arcade Physics: gravity, coyote time, jump buffering, one-way platforms, moving platforms and camera follow. Not for Matter.js rigid-body simulation or 3D physics.

## Méthode

1. Activer physics arcade avec gravité y ~ 900-1200 px/s² selon l'échelle des sprites ; debug:false en production, true pendant le réglage des hitbox.
2. Hitbox du joueur plus petite que le sprite (ex. 24x36 pour un sprite 32x48) et décalée aux pieds : les collisions paraissent justes.
3. Coyote time : mémoriser le dernier instant où body.blocked.down était vrai ; autoriser le saut 90-120 ms après avoir quitté le bord.
4. Jump buffer : mémoriser l'appui saut 100-150 ms ; si le joueur atterrit dans cette fenêtre, sauter immédiatement.
5. Saut variable : si le bouton est relâché pendant la montée, multiplier velocity.y par 0,5 une seule fois.
6. Vitesse horizontale : accélération + drag plutôt que setVelocityX sec, maxVelocity plafonnée ; sol et air avec des accélérations différentes.
7. Plateformes one-way : body.checkCollision.down=false sur la plateforme, ou processCallback qui n'autorise la collision que si le joueur descend et est au-dessus.
8. Plateformes mobiles : immovable + velocity, ou tween avec onUpdate qui déplace aussi le joueur posé dessus (delta appliqué).
9. Caméra : startFollow avec lerp 0,08-0,12, deadzone, limites du monde ; léger lookahead dans le sens du déplacement.
10. Ennemis patrouilleurs : groupe physique, inversion au bord (test tuile devant/below) et au mur (blocked.left/right).
11. Chute mortelle : zone sous le niveau ou y > worldHeight -> respawn au checkpoint, pas restart complet sauf demande.
12. Échelle de temps : tester à 30, 60 et 120 Hz ; Arcade intègre le delta, mais les seuils en ms (coyote/buffer) doivent rester en temps réel.

## Exemple — Coyote + buffer

```js
update(time){
  if(this.player.body.blocked.down) this.lastGrounded=time;
  if(Phaser.Input.Keyboard.JustDown(this.jumpKey)) this.jumpAt=time;
  const canJump = time-this.lastGrounded<110;
  const wantsJump = time-this.jumpAt<130;
  if(canJump && wantsJump){ this.player.setVelocityY(-520);
    this.lastGrounded=0; this.jumpAt=0; }
}
```

## Pièges fréquents

- Hitbox = sprite entier : le joueur accroche les coins et semble injuste.
- Saut sans buffer/coyote : contrôles 'lourds', joueurs qui accusent le jeu.
- Plateforme mobile en tween sans porter le joueur : il glisse et tombe.
- Gravité copiée d'un tutoriel à une autre échelle : saut flottant ou écrasé.
- Debug physics laissé actif en production.

## Critères de validation (QA)

- [ ] Sauter après avoir quitté un bord (fenêtre coyote) fonctionne de façon reproductible.
- [ ] Appui saut juste avant l'atterrissage déclenche le saut à l'impact.
- [ ] Saut court et saut long mesurablement différents.
- [ ] Traverser une plateforme one-way par dessous, atterrir dessus par dessus.
- [ ] Rester sur une plateforme mobile un aller-retour complet sans glisser.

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
