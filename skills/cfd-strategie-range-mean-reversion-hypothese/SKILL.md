---
name: cfd-strategie-range-mean-reversion-hypothese
description: "Cadrer l'hypothèse « range et retour à la moyenne » en règles testables : détection de range, bornes, déclencheur aux extrêmes, risque de cassure, SL/TP. À utiliser en backtest/paper avant tout réel."
---

# CFD — Hypothèse range / retour à la moyenne (à tester, jamais un signal)

Vendre le haut d'un range et acheter le bas semble simple jusqu'au jour où le range casse et que la perte efface dix petits gains. Cette hypothèse n'est testable qu'avec une détection de range objective et un traitement explicite du risque de cassure.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Définitions mesurables à fixer

- Range : prix contenu entre deux bornes définies (plus haut/bas de N bougies, bandes) pendant une durée minimale, pente de moyenne proche de zéro.
- Extrême : contact avec la borne à une tolérance près, éventuellement confirmé par un indicateur borné au-delà d'un seuil écrit.
- Déclencheur : rejet mesurable à la borne (clôture revenant dans le range, figure définie), jamais l'anticipation « ça doit rebondir ».
- Largeur minimale du range par rapport au spread : si le spread mange une part importante de l'objectif, pas de trade.

## 2. Invalidation et risque

- SL au-delà de la borne, à distance définie : la cassure est le scénario qui tue cette hypothèse, il doit coûter au maximum le risque prévu (≤ 0,5 %).
- TP vers le milieu ou la borne opposée, fixé d'avance ; vérifier que le ratio reste acceptable après coûts.
- Aucun renforcement si le prix s'éloigne : moyenner à la baisse dans une cassure est la martingale interdite.
- Limite d'occurrences par range : après deux échecs sur la même borne, le range est considéré comme cassé.

## 3. Conditions d'exclusion

- Tendance forte détectée par le critère de contexte : l'hypothèse range ne s'applique pas.
- Annonce majeure imminente : les ranges cassent souvent sur les nouvelles.
- Volatilité en expansion (ATR croissant au-delà d'un seuil) : régime incompatible à définir.

## 4. Validation avant réel

- Backtest incluant les périodes de cassure violente, pas seulement les beaux ranges.
- Statistique clé : gain moyen des retours réussis vs perte moyenne des cassures, coûts inclus, en R.
- Paper trading avec captures des bornes tracées avant l'entrée.
- Comparer avec l'hypothèse inverse (breakout) sur les mêmes données pour comprendre le régime.

## 5. Ce que cette skill interdit

- Redessiner les bornes après la cassure pour prétendre qu'on était « encore dans le range ».
- Élargir le SL « parce que le range va tenir » : c'est le moment exact où l'hypothèse meurt.
- Présenter un contact de borne en direct comme une recommandation.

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

