---
name: cfd-strategie-breakout-retest-hypothese
description: "Cadrer l'hypothèse « cassure de niveau puis retest » en règles testables : niveau objectif, critère de cassure, fenêtre de retest, faux breakouts, SL/TP. À utiliser en backtest/paper uniquement avant validation."
---

# CFD — Hypothèse breakout + retest (à tester, jamais un signal)

Les cassures attirent parce qu'elles promettent du mouvement ; les faux breakouts punissent ceux qui entrent sans plan. L'hypothèse retest attend que le prix revienne tester le niveau cassé avant d'entrer — encore faut-il définir chaque étape sans ambiguïté pour pouvoir la tester.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Définitions mesurables à fixer

- Niveau : plus haut/bas d'une période définie, bord de range mesuré, ligne tracée selon une règle écrite — pas « un niveau que je vois ».
- Cassure : clôture au-delà du niveau d'au moins X (en points ou en fraction d'ATR), pas une simple mèche.
- Retest : retour du prix dans une bande de tolérance autour du niveau, dans un délai maximal de N bougies.
- Déclencheur d'entrée sur retest : rejet mesurable (clôture repassant du bon côté, bougie d'englobement définie).

## 2. Invalidation et risque

- SL de l'autre côté du niveau retesté, avec une marge définie ; taille pour ≤ 0,5 % de risque.
- Si le prix traverse le niveau et clôture franchement au-delà : hypothèse invalidée, sortie au SL sans discussion.
- TP : projection mesurée (hauteur du range) ou multiple de R, fixé avant l'entrée.
- Compter les faux breakouts dans les statistiques : ils font partie de l'hypothèse, pas des « exceptions ».

## 3. Conditions d'exclusion

- Cassure pendant une annonce majeure ou un spread anormalement large : exclue ou traitée comme une autre hypothèse.
- Niveau déjà cassé et retesté plusieurs fois : la « fraîcheur » du niveau fait partie des critères à tester.
- Volume/participation : si l'hypothèse l'utilise, définir la source de données CFD (volume du broker ≠ volume du marché).

## 4. Validation avant réel

- Backtest avec coûts réels en supposant SL touché avant TP dans la même bougie.
- Statistiques séparées : cassures avec retest, sans retest, faux breakouts — pour savoir ce que le retest apporte vraiment.
- Paper trading échantillon fixé d'avance, journal des niveaux tracés avant les faits (capture horodatée).

## 5. Ce que cette skill interdit

- Tracer le niveau après coup pour faire coïncider la cassure avec l'entrée réelle.
- Entrer sur la cassure « parce que ça part » alors que l'hypothèse testée est le retest : c'est une autre hypothèse, à tester séparément.
- Déplacer le SL sous le niveau « pour laisser respirer » après l'entrée.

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

