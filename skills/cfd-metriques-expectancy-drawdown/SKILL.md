---
name: cfd-metriques-expectancy-drawdown
description: "Lire les métriques d'un backtest ou d'un journal CFD sans se mentir : expectancy en R, profit factor, drawdown maximal, limites du Sharpe, taille d'échantillon et intervalles de confiance. À utiliser pour juger une stratégie ou un historique."
---

# CFD — Métriques honnêtes : expectancy, profit factor, drawdown, Sharpe

Un pourcentage de trades gagnants ne dit presque rien. Ce qui compte : combien on gagne quand on gagne, combien on perd quand on perd, combien de trades soutiennent ces chiffres, et quelle chute il a fallu traverser. Cette skill impose une lecture complète et prudente des métriques.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Expectancy, la métrique centrale

- Expectancy en R = (taux de gain × gain moyen en R) − (taux de perte × perte moyenne en R), coûts inclus.
- Seuil de rentabilité : avec un ratio gain/perte de 2, il faut gagner plus d'un tiers des trades ; avec 0,5, plus des deux tiers.
- Exprimer aussi en euros par trade au risque réel (0,5 % max) pour sentir l'ordre de grandeur.
- Une expectancy de +0,05 R sur 40 trades est indiscernable de zéro : toujours associer l'effectif.

## 2. Profit factor et ses limites

- Profit factor = gains bruts / pertes brutes ; > 1 ne suffit pas, regarder sa stabilité par période.
- Un profit factor porté par 2 trades exceptionnels sur 100 est fragile : recalculer sans le meilleur trade.
- Comparer le profit factor en échantillon et hors échantillon ; l'écart mesure le surajustement.

## 3. Drawdown : le prix psychologique et financier

- Drawdown maximal = plus forte chute pic-à-creux de l'équité ; le traduire en euros et en % du capital.
- Récupérer une perte de d exige un gain de d/(1−d) : −20 % demande +25 %, −50 % demande +100 %.
- Regarder aussi la durée du drawdown (temps sous l'eau) : des mois sans nouveau sommet usent la discipline.
- Série de pertes la plus longue : avec 50 % de gains, 7 pertes d'affilée arrivent normalement ; le plan doit les supporter à 0,5 % par trade.

## 4. Sharpe : utile, très surinterprété

- Sharpe suppose des rendements à peu près gaussiens ; les CFD ont des queues épaisses (gaps, annonces) qu'il sous-estime.
- Annualiser un Sharpe intraday par √252 sans tenir compte de l'autocorrélation gonfle le chiffre.
- Sur petit échantillon, l'erreur-type du Sharpe est énorme : un Sharpe de 2 sur 3 mois ne prouve rien.
- Préférer le couple expectancy en R + drawdown maximal + nombre de trades à un Sharpe isolé.

## 5. Taille d'échantillon et incertitude

- En dessous d'environ 30 trades, décrire, ne pas conclure ; viser 100+ trades pour une première lecture.
- Donner un intervalle approximatif (bootstrap ou erreur-type) autour de l'expectancy plutôt qu'un chiffre sec.
- Séparer les régimes : tendance, range, forte volatilité ; une moyenne globale peut cacher un régime désastreux.
- Toute métrique présentée sans période, instrument, coûts et effectif est irrecevable.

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

