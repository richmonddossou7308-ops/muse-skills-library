# Mini-jeux réseaux sociaux — partage et défis

Un mini-jeu social vit par le partage du résultat : session courte, score lisible en image, défi à un ami en un tap. Le partage doit être volontaire et honnête, jamais forcé ni trompeur.

## Quand l'utiliser

Use when designing a shareable social mini-game: 30-90 second sessions, score cards, friend challenges and WhatsApp/Facebook sharing without fake engagement. Not for fake followers, engagement bait automation, or gambling.

## Méthode

1. Session 30-90 s, compréhensible sans tutoriel, rejouable immédiatement après le résultat.
2. Carte de résultat partageable : score, niveau atteint, visuel du jeu, générée en image (canvas) au format adapté au réseau visé.
3. Partage natif d'abord : navigator.share si disponible, sinon liens WhatsApp/Facebook avec texte pré-rempli modifiable par l'utilisateur.
4. Défi entre amis par lien avec paramètre (score à battre, graine du niveau) : même niveau pour les deux, comparaison juste.
5. Aucun partage forcé pour continuer, aucune fausse notification, aucun faux classement avec des bots présentés comme des humains.
6. Classement honnête : amis réels ou scores locaux ; si classement public, modération des pseudos et anti-triche basique (score borné côté serveur si serveur il y a).
7. Hook des 3 premières secondes : action immédiate, pas de menu avant de jouer (bouton jouer = jeu).
8. Fin de partie qui donne envie de rejouer : 'à 12 points de ton record', pas de culpabilisation.
9. Poids léger : le lien partagé doit s'ouvrir vite sur 3G, sinon le défi meurt avant de commencer.
10. Métadonnées de partage (Open Graph) : titre, image, description exacts — ce que l'ami voit est ce qu'il obtient.
11. Respect des règles des plateformes : pas d'incitation artificielle aux partages en masse, pas de promesse de gain.
12. Mesurer : partages par partie, taux d'ouverture des défis, rejoues — améliorer le jeu, pas forcer le viral.

## Exemple — Défi par lien

```text
https://exemple.bj/jeu/?defi=1240&graine=42
- graine : même niveau généré pour les deux joueurs
- defi : score à battre affiché avant de jouer
- résultat : comparaison claire, bouton revanche
```

## Pièges fréquents

- Partage obligatoire pour débloquer la suite.
- Faux classement ou faux amis pour simuler la popularité.
- Image de partage qui promet autre chose que le jeu réel.
- Session de 5 minutes avant le premier résultat partageable.
- Lien de défi qui charge 6 Mo sur 3G.

## Critères de validation (QA)

- [ ] Partie complète + carte de résultat en < 90 s.
- [ ] Partage volontaire en 1-2 taps, texte modifiable.
- [ ] Défi par lien : même niveau, score à battre affiché.
- [ ] Aucun mécanisme de faux engagement ni de gain promis.
- [ ] Ouverture du lien testée sur connexion lente.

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
- Le défi doit se comprendre depuis la seule image partagée.
- Revanche en un tap après le résultat, sans repasser par un menu.
- Aucun message envoyé au nom du joueur sans son geste explicite.
