# Contrôles tactiles mobiles pour jeux web

Sur mobile, le contrôle tactile est le jeu : zones larges, retour visuel immédiat, multi-touch réel (se déplacer ET sauter). Un joystick copié du desktop sans test sur téléphone échoue toujours.

## Quand l'utiliser

Use when designing touch controls for a mobile web game: virtual joystick, buttons, multi-touch, safe areas and preventing scroll/zoom. Not for native app gestures or gamepad mapping.

## Méthode

1. Empêcher le navigateur de voler les gestes : touch-action:none sur le canvas, preventDefault sur les zones de jeu, pas de zoom double-tap.
2. Joystick flottant (apparaît où le pouce touche, moitié gauche) plutôt que fixe : plus confortable sur toutes les tailles de main.
3. Zone morte du joystick ~15 % et courbe de réponse douce ; direction analogique si le jeu s'y prête, sinon 8 directions franches.
4. Boutons d'action moitié droite, diamètre tactile >= 56 px, espacés pour éviter les appuis croisés, retour visuel (état pressé) immédiat.
5. Multi-touch par pointerId : suivre chaque doigt séparément (Pointer Events), un doigt = un contrôle, relâchement propre hors zone.
6. Safe areas : tenir compte des encoches/barres (env(safe-area-inset-*)) et ne rien mettre sous le pouce au repos sans le vouloir.
7. Orientation : verrouiller ou adapter ; message clair si le jeu exige le paysage, avec le jeu en pause derrière.
8. Alternative un-doigt quand c'est possible (tap pour sauter, glisser pour viser) : plus accessible qu'un joystick pour les jeux casual.
9. Latence : réagir sur pointerdown, pas sur click (délai) ; aucun debounce sur les actions de jeu.
10. Tester sur vrai téléphone d'entrée de gamme, pouces réels, en marchant : c'est là que les zones trop petites se révèlent.
11. Ne pas masquer l'action : contrôles semi-transparents, HUD hors des zones de pouce.
12. Fallback clavier/souris pour desktop détecté par matchMedia('(pointer:fine)') plutôt que par user-agent.

## Exemple — Joystick flottant (principe)

```js
zone.addEventListener('pointerdown',e=>{
  joy.id=e.pointerId; joy.ox=e.clientX; joy.oy=e.clientY;
  zone.setPointerCapture(e.pointerId);
});
zone.addEventListener('pointermove',e=>{
  if(e.pointerId!==joy.id) return;
  const dx=e.clientX-joy.ox, dy=e.clientY-joy.oy;
  const d=Math.hypot(dx,dy), max=48;
  joy.x=d>8? dx/Math.max(d,max)*Math.min(d,max)/max : 0;
  joy.y=d>8? dy/Math.max(d,max)*Math.min(d,max)/max : 0;
});
```

## Pièges fréquents

- Écouter click au lieu de pointerdown : latence et doubles déclenchements.
- Un seul doigt géré : impossible de courir et sauter ensemble.
- Page qui scrolle ou zoome pendant la partie.
- Boutons de 32 px sous les pouces : appuis manqués constants.
- Tester uniquement à la souris dans l'émulateur desktop.

## Critères de validation (QA)

- [ ] Courir + sauter simultanément au multi-touch, sans perte de suivi.
- [ ] Aucun scroll/zoom/pull-to-refresh pendant une partie complète.
- [ ] Cibles tactiles >= 56 px, retour visuel à l'appui.
- [ ] Jouable sur petit écran et grand écran, encoches respectées.
- [ ] Testé sur téléphone réel, pas seulement en émulation.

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
