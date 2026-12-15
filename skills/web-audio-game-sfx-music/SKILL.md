# Son de jeu web — Web Audio, SFX et musique

Le navigateur bloque l'audio avant un geste utilisateur : tout jeu web doit débloquer l'AudioContext au premier tap/clic, puis mixer proprement SFX et musique avec un mute persistant.

## Quand l'utiliser

Use when adding game sound with Web Audio API: unlock on first gesture, synthesized SFX, music loops, mixing, mute and low-bandwidth audio budgets. Not for studio music production or voice acting.

## Méthode

1. Créer/réprendre l'AudioContext sur le premier geste (pointerdown/keydown) ; afficher 'toucher pour le son' si nécessaire, jamais supposer l'autoplay.
2. Architecture de mixage : master -> bus musique + bus SFX, volumes séparés, mute global persistant (localStorage).
3. SFX synthétisés pour les sons courts (saut, pièce, clic) : oscillateur + enveloppe de gain, zéro fichier à télécharger.
4. Variation aléatoire légère de pitch (±5 %) sur les SFX répétés pour éviter l'effet mitraillette identique.
5. Musique en boucle : fichier compressé court (30-60 s) bouclé proprement, ou séquenceur Web Audio pour un poids minimal.
6. Budget poids : viser < 300 Ko d'audio total pour un mini-jeu mobile ; mono pour les SFX, stéréo seulement si utile.
7. Chargement paresseux : musique du niveau chargée après le premier écran, SFX critiques d'abord.
8. Ne pas empiler : limiter les voix simultanées du même SFX (ex. max 4 pièces), couper les sons hors écran.
9. Ducking léger : baisser la musique de 3-6 dB pendant un jingle de victoire, puis restaurer en fondu.
10. Pause du jeu = pause/atténuation de la musique ; onglet caché = silence (visibilitychange).
11. Retour haptique mobile en complément (navigator.vibrate court) seulement si l'utilisateur l'accepte, jamais en boucle.
12. Tester sans le son : le jeu doit rester compréhensible muet (retours visuels doublent les signaux sonores importants).

## Exemple — SFX synthétisé 'pièce'

```js
function piece(ctx,dest){
  const o=ctx.createOscillator(), g=ctx.createGain();
  o.type='square';
  o.frequency.setValueAtTime(988,ctx.currentTime);
  o.frequency.setValueAtTime(1319,ctx.currentTime+0.08);
  g.gain.setValueAtTime(0.15,ctx.currentTime);
  g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+0.25);
  o.connect(g).connect(dest); o.start(); o.stop(ctx.currentTime+0.3);
}
```

## Pièges fréquents

- AudioContext créé au chargement : son bloqué, erreurs console.
- Musique de 4 Mo pour un mini-jeu : abandon avant la fin du chargement.
- Même SFX identique 20 fois par seconde sans variation ni limite.
- Pas de mute, ou mute non persistant entre sessions.
- Signaux uniquement sonores : jeu incompréhensible en mode silencieux.

## Critères de validation (QA)

- [ ] Son débloqué au premier geste sur Chrome/Safari mobile et desktop.
- [ ] Mute persistant, volumes musique/SFX séparés fonctionnels.
- [ ] Poids audio total mesuré dans le budget annoncé.
- [ ] Aucune saturation quand 10 SFX se déclenchent ensemble.
- [ ] Jeu jouable et compréhensible entièrement muet.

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
