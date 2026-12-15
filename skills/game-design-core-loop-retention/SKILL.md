# Game design — boucle de base et rétention honnête

La boucle de base est l'action répétée toutes les 5-30 secondes qui doit être satisfaisante seule. Si elle n'est pas amusante sans récompenses autour, aucune méta-progression ne la sauvera.

## Quand l'utiliser

Use when designing the core loop, session length, goals and honest retention hooks of a casual 2D web or social mini-game. Not for gambling mechanics, dark patterns, or paid loot-box design.

## Méthode

1. Écrire la boucle en une phrase : verbe + objet + retour immédiat (ex. 'viser, tirer, voir l'ennemi éclater et le score monter').
2. Prototype gris (formes, pas d'art) et tester la boucle seule 2 minutes : si le testeur s'ennuie, corriger la boucle, pas ajouter des menus.
3. Retour immédiat < 100 ms : son, particules, score, tremblement léger — chaque action réussie se voit et s'entend.
4. Objectif de session clair : niveau de 60-180 s pour un mini-jeu social, fin nette, écran de résultat avec rejouer/partager.
5. Progression visible : étoiles, carte de niveaux, collection — le joueur sait où il en est et ce qui vient ensuite.
6. Variété par combinaison : nouveaux obstacles/ennemis introduits un par un, puis combinés ; pas 10 nouveautés d'un coup.
7. Difficulté et récompense liées : réussir un passage dur donne plus (points, étoile) que farmer un passage facile.
8. Rétention honnête : défi quotidien, nouveau niveau, classement entre amis — jamais de fausse rareté, compte à rebours mensonger ou récompense aléatoire payante.
9. Point d'arrêt naturel : fin de niveau = sortie propre ; ne pas punir l'arrêt (pas de perte de progression si on ferme).
10. Mesurer : taux de fin du niveau 1, rejoues par session, niveau d'abandon — décider sur données, pas sur intuition seule.
11. Accessibilité dès la boucle : contrôles à un doigt si possible, tolérance d'erreur, pas de réflexe < 200 ms exigé sans alternative.
12. Documenter la boucle, la session cible et les métriques dans une page de design avant de produire l'art final.

## Exemple — Grille d'évaluation d'une boucle

```text
Verbe principal : ______  Retour immédiat : ______
Durée d'une itération : ___ s   Durée de session : ___ min
Objectif visible : ______  Raison de rejouer : ______
Niveau d'abandon observé : ___  Correctif : ______
```

## Pièges fréquents

- Méta-progression riche sur une boucle ennuyeuse.
- Récompenses aléatoires ou fausse urgence pour retenir (dark patterns).
- Sessions sans fin ni point d'arrêt pour un jeu casual.
- Dix mécaniques introduites au niveau 1.
- Décider sans jamais faire jouer quelqu'un d'autre.

## Critères de validation (QA)

- [ ] Un testeur neuf comprend la boucle sans explication en < 30 s.
- [ ] Session complète (début->résultat->rejouer) sans impasse.
- [ ] Taux de fin niveau 1 mesuré sur au moins 5 testeurs.
- [ ] Aucun mécanisme de fausse rareté, de pari ou de gain promis.
- [ ] Page de design d'une page livrée avec la boucle et les métriques.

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
- Rejouer la boucle seule, sans menus ni récompenses, doit rester plaisant 2 minutes.
- Si un testeur demande 'et après ?', la progression n'est pas assez visible.
- Toute mécanique de rétention doit pouvoir s'expliquer honnêtement au joueur.
