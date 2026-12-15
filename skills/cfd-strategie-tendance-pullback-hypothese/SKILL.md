---
name: cfd-strategie-tendance-pullback-hypothese
description: "Cadrer l'hypothèse « tendance puis repli » en règles testables : définition de tendance, zone de pullback, déclencheur, invalidation, SL/TP, conditions d'abandon. À utiliser pour backtester/paper-trader, jamais comme signal garanti."
---

# CFD — Hypothèse tendance + pullback (à tester, jamais un signal)

« Acheter le repli dans une tendance haussière » n'est pas une stratégie, c'est un slogan. Cette skill le transforme en hypothèse falsifiable : chaque terme est défini par un critère mesurable, chaque règle peut être rejouée sur l'historique et en démo avant tout réel.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Définitions mesurables à fixer

- Tendance : par ex. prix au-dessus d'une moyenne longue ET pente positive, ou suite de sommets/creux croissants — un seul critère, écrit.
- Pullback : retracement vers une zone définie (moyenne courte, dernier support, pourcentage de l'impulsion) sans casser la structure.
- Déclencheur : bougie de rejet, reprise du plus haut de la bougie précédente, ou croisement — un seul, sans discrétion.
- Timeframes : un timeframe de contexte (tendance) et un d'exécution ; ne pas mélanger après coup.

## 2. Invalidation et risque

- SL sous le creux du pullback (ou au-delà de la zone), distance mesurée avant l'entrée ; taille calculée pour ≤ 0,5 % de risque.
- Si la distance au SL impose une taille inférieure au minimum tradable, le trade n'existe pas.
- TP défini d'avance (ancien sommet, multiple de R) ; ratio minimal exigé écrit dans le plan.
- Invalidation de l'hypothèse globale : nombre de pertes ou drawdown au-delà duquel on arrête et on réévalue.

## 3. Conditions d'exclusion

- Pas d'entrée contre une annonce majeure imminente sur l'instrument.
- Pas d'entrée si le spread constaté dépasse le seuil fixé (liquidité insuffisante).
- Pas de troisième tentative sur la même zone après deux échecs : la zone est probablement cassée.
- Session limitée aux heures où l'instrument est liquide et où l'utilisateur est disponible pour surveiller.

## 4. Validation avant réel

- Backtest avec coûts réels et audit des biais, puis walk-forward si des paramètres sont ajustés.
- Paper trading sur un échantillon fixé d'avance (ex. 30 trades) en respectant exactement les règles.
- Comparer les résultats par force de tendance : l'hypothèse peut ne valoir que dans un régime.
- Journal complet de chaque occurrence, y compris les signaux non pris et pourquoi.

## 5. Ce que cette skill interdit

- Présenter un pullback repéré en direct comme une recommandation d'achat/vente.
- Ajuster les définitions après une perte pour « expliquer » qu'il ne fallait pas entrer.
- Renforcer si le prix continue contre la position : le pullback qui casse la structure est une invalidation, pas une occasion.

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

