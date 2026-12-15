# Game design — courbe de difficulté et équilibrage

Une bonne courbe alterne tension et respiration : monter, plateau d'apprentissage, pic, récompense. Équilibrer, c'est mesurer où les joueurs échouent et corriger ce point précis.

## Quand l'utiliser

Use when tuning difficulty curves, dynamic difficulty, fail states and playtest metrics for a 2D game. Not for monetization tuning or gambling odds.

## Méthode

1. Définir la cible : public (casual/confirmé), taux de réussite visé par niveau (ex. 85 % niveau 1 -> 55 % niveau 10).
2. Introduire une nouveauté à la fois, la laisser pratiquer en sécurité, puis la tester sous pression.
3. Courbe en dents de scie : pic de difficulté, puis niveau plus facile qui récompense et consolide.
4. Paramètres exposés en données (vitesse ennemis, fréquence, vie) par niveau dans un tableau, pas en dur dans le code.
5. Échec juste : le joueur doit voir pourquoi il a perdu ; pas de mort hors écran ni d'obstacle invisible.
6. Reprise rapide : respawn < 2 s, checkpoint avant le passage dur ; la punition est de réessayer, pas d'attendre.
7. Difficulté dynamique discrète et bornée : après 3 échecs, légère aide (plus de temps/vie) ; jamais l'inverse en cachette pour frustrer.
8. Options d'accessibilité : mode facile, vitesse réduite, aides visuelles — sans bloquer la progression.
9. Playtest instrumenté : morts par position, temps par niveau, abandons ; carte de chaleur des échecs avant tout réglage.
10. Régler un paramètre à la fois et re-mesurer ; noter chaque changement et son effet dans un journal d'équilibrage.
11. Boss/pic final : combine des mécaniques connues, pas une mécanique nouvelle jamais enseignée.
12. Vérifier les extrêmes : joueur très lent et joueur expert terminent tous deux sans ennui ni mur.

## Exemple — Tableau d'équilibrage

```text
Niveau | Nouveauté | Vitesse | Densité | Réussite visée | Réussite mesurée
1      | saut      | 1.0     | faible  | 85%            | ?
2      | pics      | 1.0     | faible  | 80%            | ?
3      | -         | 1.15    | moyenne | 70%            | ?
```

## Pièges fréquents

- Difficulté qui monte en ligne droite sans respiration.
- Mur brutal au niveau 3 : abandon massif invisible sans métriques.
- Punir l'échec par de l'attente ou la perte de tout.
- Régler cinq paramètres à la fois : impossible de savoir ce qui a aidé.
- Tester uniquement avec des joueurs experts (ou soi-même).

## Critères de validation (QA)

- [ ] Taux de réussite mesuré par niveau sur testeurs réels.
- [ ] Aucun pic d'échec inexpliqué sur la carte des morts.
- [ ] Reprise après échec < 2 s, checkpoint avant chaque passage dur.
- [ ] Journal d'équilibrage tenu, un paramètre par itération.
- [ ] Mode facile/accessibilité fonctionnel sans blocage.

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
- Un échec compris est un échec accepté : toujours montrer la cause.
- La courbe se juge sur les abandons, pas sur l'avis des seuls finisseurs.
- Garder une marge : viser légèrement plus facile que l'intuition initiale.
