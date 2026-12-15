# Canvas 2D — boucle de jeu à pas fixe

Sans moteur, la boucle fait tout : requestAnimationFrame donne un delta variable selon l'écran (60/120 Hz, onglets ralentis). Un pas de simulation fixe avec accumulateur rend la physique identique partout.

## Quand l'utiliser

Use when writing a vanilla Canvas 2D game loop with fixed-timestep update, interpolation, delta clamping and pause on visibility change. Not for Phaser/PixiJS scenes or WebGL rendering.

## Méthode

1. Séparer update(dtFixe) et render(alpha) : la simulation avance par pas constants (ex. 1/60), le rendu interpole entre deux états.
2. Accumulateur : acc += delta réel clampé à 250 ms max ; while(acc >= pas){ update(pas); acc -= pas; } ; alpha = acc/pas.
3. Clamper le delta évite la 'spirale de la mort' après un onglet en arrière-plan : au retour, pas de rattrapage de 10 s de physique.
4. Écouter visibilitychange : pause automatique, reprise sans saut de temps (réinitialiser le timestamp).
5. Entrées échantillonnées dans update, pas dans les handlers d'événements : les handlers posent des drapeaux, update les consomme (évite les doubles sauts).
6. État précédent/conservé pour l'interpolation : prevX/prevY avant chaque update, rendu à prev + (curr-prev)*alpha.
7. Redimensionnement : canvas à la taille CSS x devicePixelRatio plafonné à 2, ctx.setTransform(dpr,0,0,dpr,0,0), coordonnées logiques stables.
8. Effacer efficacement : clearRect plein écran suffit pour un mini-jeu ; dirty rectangles seulement si le profilage le prouve.
9. Ordre de rendu fixe : fond, entités triées par y si vue de dessus, effets, HUD. Aucun tri dans la boucle chaude sans besoin.
10. Compteur FPS et temps d'update affichables en debug (touche ou ?debug=1), retirés ou masqués en production.
11. Pools d'objets pour particules/projectiles : réutiliser plutôt qu'allouer dans update (GC = saccades).
12. Arrêt propre : cancelAnimationFrame et retrait des écouteurs quand le jeu est démonté (page SPA, modale fermée).

## Exemple — Squelette

```js
const PAS=1000/60; let acc=0, avant=performance.now();
function frame(now){
  acc += Math.min(now-avant, 250); avant=now;
  while(acc>=PAS){ update(PAS/1000); acc-=PAS; }
  render(acc/PAS);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
```

## Pièges fréquents

- Physique en delta variable : jeu 2x plus rapide sur écran 120 Hz.
- Pas de clamp : retour d'onglet = téléportation à travers les murs.
- Allocations dans update (tableaux, objets littéraux par frame) : micro-freezes GC.
- DPR non géré : rendu flou sur mobile ou canvas 4x trop grand.
- Événements clavier qui modifient directement la position.

## Critères de validation (QA)

- [ ] Même vitesse de jeu mesurée à 60 Hz et 120 Hz (ou throttling CPU).
- [ ] Retour après 30 s d'onglet caché : aucune téléportation ni explosion physique.
- [ ] FPS stable, temps d'update < 4 ms sur téléphone d'entrée de gamme.
- [ ] Rendu net sur écran retina/mobile sans perte de performance.
- [ ] Pause/reprise et démontage sans boucle fantôme.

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
