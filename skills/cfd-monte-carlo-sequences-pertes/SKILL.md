---
name: cfd-monte-carlo-sequences-pertes
description: "Utiliser la simulation Monte-Carlo sur un historique de trades CFD pour estimer drawdowns plausibles, séries de pertes et risque de ruine au risque de 0,5 %. À utiliser avant d'augmenter la taille ou de juger une stratégie."
---

# CFD — Monte-Carlo : séquences de pertes et survie du capital

L'ordre historique des trades n'est qu'un tirage parmi d'autres : la même stratégie, avec les mêmes trades mélangés, peut traverser un drawdown bien plus profond. Monte-Carlo explore ces ordres alternatifs pour dimensionner le risque sur le pire plausible, pas sur le passé exact.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Entrées honnêtes

- Partir des résultats en R nets de coûts d'un échantillon réel (journal ou OOS), pas d'un backtest optimisé.
- Échantillon minimal : en dessous d'environ 30 trades, la simulation décrit surtout le bruit — le dire.
- Inclure les trades perdants et les entorses tels qu'ils ont eu lieu ; expurger les « accidents » fausse tout.

## 2. Simulations à produire

- Rééchantillonnage avec remise (bootstrap) de N trades, milliers de trajectoires, risque fixe par trade.
- Distribution du drawdown maximal : médiane, 90e et 95e percentiles, pire cas simulé.
- Distribution de la plus longue série de pertes et de la perte cumulée sur une semaine/mois.
- Probabilité de toucher la limite de perte journalière ou un seuil d'arrêt global défini d'avance.

## 3. Lecture pour le dimensionnement

- Si le drawdown au 95e percentile dépasse ce que l'utilisateur peut supporter financièrement et psychologiquement, la taille baisse — pas l'inverse.
- Vérifier la survie à 0,5 % par trade ; simuler aussi 0,25 % pour comparer le confort, jamais au-dessus du plafond.
- Récupération : temps et gain nécessaires après le drawdown simulé médian et extrême.
- Un risque de ruine non négligeable, même avec expectancy positive, disqualifie le dimensionnement.

## 4. Limites de la méthode

- Monte-Carlo suppose les trades indépendants et identiquement distribués : les régimes de marché violent cette hypothèse.
- Il ne crée aucune information nouvelle : un échantillon biaisé donne des simulations biaisées avec une fausse précision.
- Les queues extrêmes (gap au-delà du SL) doivent être ajoutées comme scénarios si l'historique n'en contient pas.
- Ne jamais présenter un percentile simulé comme une garantie (« au pire −12 % ») : c'est une estimation conditionnelle.

## 5. Décision tracée

- Seuils d'arrêt écrits avant le réel : drawdown ou série de pertes déclenchant pause et revue complète.
- Rapport archivé avec l'échantillon source, le nombre de trajectoires et les percentiles.
- Refaire la simulation à chaque revue mensuelle avec l'échantillon enrichi.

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

