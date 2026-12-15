---
name: cfd-strategie-momentum-session-hypothese
description: "Cadrer l'hypothèse « momentum d'ouverture de session » en règles testables : session et fuseau, fenêtre d'observation, déclencheur, gestion du spread d'ouverture et des annonces. À utiliser en backtest/paper avant réel."
---

# CFD — Hypothèse momentum de session (à tester, jamais un signal)

Les ouvertures de session (Londres, New York) concentrent liquidité et mouvements directionnels, mais aussi spreads élargis et faux départs. Une hypothèse de momentum de session doit définir l'horloge, la fenêtre et les exclusions au quart d'heure près pour être testable.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Définitions mesurables à fixer

- Session visée et fuseau horaire de référence écrits, avec gestion des changements d'heure été/hiver.
- Fenêtre d'observation : par ex. range des X premières minutes, puis déclencheur de cassure de ce range avec clôture confirmée.
- Filtre de direction éventuel (contexte H1/H4) défini par un critère unique.
- Heure limite d'entrée et heure de sortie forcée : l'hypothèse vit dans sa session, pas au-delà.

## 2. Invalidation et risque

- SL de l'autre côté du range d'ouverture ou à distance d'ATR définie ; taille ≤ 0,5 % de risque.
- Spread d'ouverture souvent élargi : seuil de spread maximal pour entrer, mesuré au moment du déclencheur.
- TP en multiple de R ou en extension du range, fixé avant l'entrée ; pas de « laisser courir » improvisé.
- Un seul trade par session pour cette hypothèse, sauf règle contraire écrite et testée.

## 3. Conditions d'exclusion

- Annonces majeures programmées pendant la fenêtre (calendrier économique vérifié en pré-session).
- Jours fériés des places concernées, liquidité réduite : sessions exclues listées d'avance.
- Range d'ouverture anormalement large (déjà le mouvement fait) ou anormalement étroit (piège à faux départs) : seuils écrits.

## 4. Validation avant réel

- Backtest avec horaires historiques exacts et spreads d'ouverture réalistes, pas le spread de pleine session.
- Statistiques par jour de semaine et par présence d'annonce, effectifs affichés.
- Paper trading sur plusieurs semaines pour traverser différents régimes de volatilité.
- Journal avec capture à l'ouverture et au déclencheur, horodatées.

## 5. Ce que cette skill interdit

- Changer de session ou de fenêtre après une mauvaise semaine sans relancer une validation complète.
- Entrer avant la fin de la fenêtre d'observation « pour ne pas rater » : ce n'est plus l'hypothèse testée.
- Garder la position après l'heure de sortie prévue en espérant la session suivante.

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

