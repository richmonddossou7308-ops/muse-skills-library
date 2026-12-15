# Économie de jeu — progression et récompenses saines

Une économie de jeu saine rythme les déblocages : assez de récompenses pour avancer, assez d'objectifs pour revenir. Elle ne doit jamais pousser à payer pour éviter une frustration fabriquée.

## Quand l'utiliser

Use when designing in-game currencies, unlock costs, reward pacing and progression curves for a casual game without real-money gambling. Not for loot boxes, betting odds, or pay-to-win monetization.

## Méthode

1. Une monnaie principale simple (pièces/étoiles) avant d'en ajouter une deuxième ; chaque monnaie a une source et un usage clairs.
2. Modéliser sources et puits : gains par niveau/session vs coûts de déblocage, dans un tableur, sur 20 sessions simulées.
3. Premier déblocage rapide (< 5 min) pour montrer le système ; ensuite des objectifs échelonnés courts/moyens/longs.
4. Courbe de coûts douce : chaque palier ~1,3-1,6x le précédent, pas x10 qui crée un mur.
5. Récompenses prévisibles : finir un niveau donne un montant connu ; l'aléatoire éventuel est bonus, jamais le cœur, jamais payant.
6. Pas de pay-to-win : ce qui s'achète éventuellement est cosmétique ou du contenu, pas la victoire.
7. Éviter l'inflation morte : si le joueur accumule sans rien à acheter, ajouter des puits utiles (cosmétiques, niveaux bonus).
8. Ne pas punir l'absence : pas de monnaie qui expire pour forcer le retour quotidien sous menace.
9. Transparence : prix affichés, solde visible, confirmation avant dépense importante, annulation possible.
10. Tester la simulation avec trois profils : occasionnel, régulier, intensif — aucun ne doit être bloqué ni saturé.
11. Plafonner les gains répétitifs (farmer le niveau 1) par des rendements décroissants doux.
12. Documenter les hypothèses (session type, gains) pour pouvoir rééquilibrer sur données réelles.

## Exemple — Simulation sources/puits

```text
Session type : 3 niveaux, gain moyen 120 pièces
Déblocages : skin 300, niveau bonus 500, personnage 1200
-> 1er déblocage session 3, objectif long ~session 10
Vérifier : occasionnel (1 session/sem) non bloqué
```

## Pièges fréquents

- Deuxième monnaie incompréhensible ajoutée pour brouiller les prix.
- Mur de coût qui ne se franchit qu'en payant ou en farmant des heures.
- Récompense aléatoire payante présentée comme un gain.
- Monnaie qui expire pour créer de l'urgence artificielle.
- Équilibrer sans simulation ni profils de joueurs.

## Critères de validation (QA)

- [ ] Tableur sources/puits sur 20 sessions livré avec le design.
- [ ] Premier déblocage < 5 min, objectifs courts/moyens/longs visibles.
- [ ] Aucun mécanisme payant aléatoire ni promesse de gain réel.
- [ ] Profils occasionnel/régulier/intensif simulés sans blocage.
- [ ] Prix et soldes toujours visibles, dépense confirmée.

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
- Le joueur doit pouvoir calculer combien de sessions le séparent de son objectif.
- Aucune dépense surprise : le prix se lit avant l'action qui coûte.
- Si l'économie exige un tutoriel, elle est trop compliquée.
