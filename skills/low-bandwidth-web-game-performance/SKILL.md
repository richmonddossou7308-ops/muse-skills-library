# Performance jeu web — faible bande passante

Sur 3G et Android d'entrée de gamme, le budget se compte en centaines de Ko et en millisecondes par frame. Chaque asset doit justifier son poids, et le premier écran doit arriver avant le reste.

## Quand l'utiliser

Use when optimizing a web game for slow 3G and low-end Android: asset budgets, compression, lazy loading, caching and frame-rate scaling. Not for native app optimization or server scaling.

## Méthode

1. Budget écrit avant production : ex. premier écran < 500 Ko, jeu complet < 2 Mo, audio < 300 Ko — mesuré, pas estimé.
2. Premier écran jouable ou interactif d'abord : charger le niveau 1, différer niveaux suivants, musique et décor HD.
3. Images : WebP/AVIF quand supporté avec repli PNG/JPG, tailles réelles d'affichage (pas de 2048 px pour 128 px), atlas pour regrouper.
4. Compression texte : gzip/brotli sur JS/CSS/JSON, minification, suppression du code mort ; mesurer le transféré, pas le brut.
5. Cache agressif et versionné : noms de fichiers hashés, cache long, service worker pour rejouer hors ligne après la première visite.
6. Chargement progressif honnête : barre réelle basée sur les octets, pas une animation mensongère ; reprise si la connexion coupe.
7. Qualité adaptative : détecter devicePixelRatio et FPS réel, réduire particules/résolution si < 30 FPS, sans dégrader le gameplay.
8. Éviter les bibliothèques lourdes pour un mini-jeu : Canvas vanilla ou moteur léger selon le besoin réel, peser chaque dépendance.
9. Polices : une seule famille, sous-ensemble latin, ou police système pour le HUD ; pas de 4 graisses téléchargées.
10. Tester en conditions réelles : throttling 3G lent + CPU x4 dans DevTools, et sur un vrai téléphone bas de gamme si possible.
11. Métriques suivies : temps au premier écran interactif, poids transféré total, FPS moyen sur la scène la plus lourde.
12. Mode dégradé prévu : si le chargement échoue, message clair + bouton réessayer, pas d'écran blanc.

## Exemple — Budget type mini-jeu

```text
HTML+CSS+JS (compressé) : < 150 Ko
Atlas niveau 1 (WebP)   : < 250 Ko
Audio (SFX synthétisés) : ~0 Ko, musique différée
Premier écran total     : < 500 Ko
```

## Pièges fréquents

- Tout charger avant le premier écran, musique comprise.
- Images à la taille source de l'appareil photo.
- Moteur de 1 Mo pour un jeu de mémoire de 3 écrans.
- Tester uniquement sur fibre et téléphone haut de gamme.
- Barre de chargement décorative sans rapport avec le réel.

## Critères de validation (QA)

- [ ] Poids transféré mesuré (onglet réseau) dans le budget annoncé.
- [ ] Premier écran interactif < 5 s en 3G lente simulée.
- [ ] FPS stable sur la scène la plus lourde, qualité adaptative testée.
- [ ] Revisite quasi instantanée grâce au cache, hors ligne fonctionnel si promis.
- [ ] Échec de chargement géré avec message et réessai.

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
- Mesurer sur le réseau réel visé quand c'est possible, pas seulement en simulation.
- Chaque Ko ajouté après le budget doit en retirer un autre.
- Le hors-ligne après première visite est un argument, pas un bonus caché.
