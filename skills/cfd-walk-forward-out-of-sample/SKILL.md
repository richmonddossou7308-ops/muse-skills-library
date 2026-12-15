---
name: cfd-walk-forward-out-of-sample
description: "Concevoir une validation walk-forward / out-of-sample pour une hypothèse CFD sans tricher : fenêtres figées d'avance, purge aux frontières, comptage des essais, lecture de l'efficacité. À utiliser avant tout passage en démo puis en réel."
---

# CFD — Walk-forward et out-of-sample honnêtes

Optimiser des paramètres sur le passé puis les évaluer sur ce même passé ne prouve rien. Le walk-forward répète la séquence réelle : ajuster sur une fenêtre passée, tester sur la fenêtre suivante jamais vue, avancer, et recoudre uniquement les segments hors échantillon. Cette skill fixe le protocole pour qu'il reste honnête.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Protocole figé avant de lancer

- Écrire avant tout calcul : longueur des fenêtres d'entraînement et de test, règle de choix des paramètres, métrique de sélection, nombre de fenêtres.
- Dimensionner les fenêtres en nombre de trades, pas seulement en mois : une fenêtre de test à 6 trades ne conclut rien.
- Choisir ancré (entraînement croissant) ou roulant (fenêtre fixe) et s'y tenir ; changer après coup invalide l'exercice.
- Geler la liste des instruments et des heures de session avant la première fenêtre.

## 2. Frontières propres

- Purger les trades ouverts en fin d'entraînement qui se ferment dans la fenêtre de test : ils fuient de l'information.
- Laisser un embargo (gap) entre entraînement et test si les indicateurs ont une longue mémoire (moyennes longues, ATR).
- Ne jamais regarder le segment de test puis réajuster : dès qu'on l'a vu et réagi, il devient de l'entraînement.

## 3. Comptage des essais

- Chaque combinaison de paramètres essayée est un essai ; les compter tous, y compris les abandonnés.
- Plus d'essais = meilleur résultat attendu par pur hasard : interpréter le vainqueur en conséquence (esprit du Deflated Sharpe de Bailey et López de Prado).
- Un paramètre « optimal » isolé entouré de voisins catastrophiques est un pic de bruit ; préférer un plateau stable.

## 4. Lecture des résultats

- Recoudre uniquement les segments out-of-sample : c'est cette courbe, et elle seule, qui est le résultat.
- Efficacité walk-forward = performance OOS / performance en échantillon : durablement très inférieure à 1, l'ajustement ne généralise pas.
- Regarder la dispersion par fenêtre, pas seulement le total : une seule fenêtre miraculeuse qui porte tout le résultat est un signal d'alerte.
- Comparer au hasard : une stratégie sans avantage doit produire un OOS proche de zéro après coûts ; sinon, chercher la fuite.

## 5. Décision

- Critères de passage écrits d'avance (ex. expectancy OOS nette positive sur au moins X trades et Y fenêtres).
- Échec = hypothèse rejetée ou retravaillée comme une nouvelle hypothèse, avec nouveau comptage d'essais — pas de retouche silencieuse.
- Succès walk-forward ne vaut pas promesse : l'étape suivante est le paper trading, pas le réel.

## Gabarit de sortie
- Contexte rappelé en tête : instrument(s), période, session, capital de référence et risque par trade retenu.
- Hypothèses écrites avant les résultats : données utilisées, coûts supposés, règles exactes appliquées.
- Résultat principal en R et en euros, toujours accompagné de l'effectif (nombre de trades ou d'occurrences).
- Résultat en conditions pessimistes à côté du résultat central, jamais relégué en note de bas de page.
- Limites et incertitudes nommées explicitement : ce que l'exercice ne permet pas de conclure.
- Décision proposée en une phrase : poursuivre, prolonger l'échantillon, retravailler ou abandonner.
- Prochaine étape concrète et datée, sans engagement d'ordre réel.
- Toute affirmation chiffrée renvoie à sa source : journal, fichier de données versionné ou page de frais consultée.
- Aucun vocabulaire de certitude (« sûr », « garanti », « toujours ») dans la conclusion.
- Si un élément manque pour conclure, l'écrire comme manquant plutôt que de le combler par une supposition.

## Contrôles finaux avant de conclure
- Les limites du cadre sont-elles respectées dans tous les scénarios présentés : 0,5 % par trade, 1 % par jour, 2 positions maximum ?
- Chaque trade évoqué comporte-t-il un stop-loss explicite et une taille calculée, pas seulement une direction ?
- Les coûts (spread, slippage, swap, conversion) sont-ils inclus ou leur absence est-elle signalée en gras ?
- L'effectif est-il suffisant pour la conclusion tirée, ou faut-il décrire sans conclure ?
- Un biais connu (lookahead, survie, sélection, surajustement) peut-il expliquer le résultat à lui seul ?
- La conclusion resterait-elle la même avec des coûts doublés ou sans le meilleur trade ?
- Rien dans la sortie ne ressemble-t-il à un signal, une recommandation personnalisée ou une promesse de gain ?
- L'utilisateur doit-il valider quelque chose avant la suite, et cette validation est-elle demandée explicitement ?
- Le document est-il archivable tel quel, daté et versionné, pour être relu en revue hebdomadaire ?

## Sources et cadre
- Page frais et charges Capital.com (spread dynamique, financement overnight sur notionnel, conversion, GSL) : à reconsulter à la date d'usage, les conditions évoluent.
- Moteurs de backtest de référence et licences : backtesting.py (AGPL-3.0), vectorbt (Apache-2.0 + Commons Clause), backtrader (GPL-3.0, peu maintenu), QuantStats (Apache-2.0) — vérifier la licence avant tout usage ou redistribution, aucun code copié ici.
- Validation : travaux de Bailey, Borwein, López de Prado et Zhu sur le surajustement des backtests (PBO, Deflated Sharpe) et walk-forward de Pardo.
- Skill originale rédigée pour ce contexte ; elle n'exécute aucun ordre et ne remplace pas un conseil financier réglementé.

