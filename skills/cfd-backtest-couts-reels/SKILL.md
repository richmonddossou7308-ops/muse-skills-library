---
name: cfd-backtest-couts-reels
description: "Modéliser honnêtement les coûts d'un backtest CFD Capital.com : spread dynamique, slippage, financement overnight sur le notionnel, conversion de devise et stop garanti. À utiliser avant de croire le moindre résultat de backtest."
---

# CFD — Backtest avec coûts réels (spread, slippage, swap)

Un backtest CFD sans coûts est une fiction flatteuse. Sur Capital.com, le spread est dynamique (il s'élargit quand la liquidité baisse : ouvertures, annonces, nuit), le financement overnight est calculé sur la valeur notionnelle totale de la position — pas sur la marge —, la conversion de devise coûte 0,7 % du taux spot pour un client retail quand le marché n'est pas dans la devise du compte, et un stop-loss garanti (GSL) facture des frais quand il se déclenche. Cette skill impose de chiffrer chacun de ces postes avant d'interpréter un résultat.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Inventaire des coûts à modéliser

- Spread : utiliser le spread typique de l'instrument aux heures réellement tradées, pas le spread minimal affiché en pleine liquidité.
- Slippage : ajouter une hypothèse explicite (par ex. 0,2 à 1 fois le spread) sur les entrées au marché et les sorties sur SL, surtout autour des annonces.
- Financement overnight (swap) : taux par nuit et par sens (long/short) appliqué au notionnel ; multiplier par le nombre de nuits réellement traversées, week-ends compris selon les règles de l'instrument.
- Conversion de devise : si le P&L est libellé dans une autre devise que le compte, appliquer le markup de conversion sur les gains comme sur les pertes.
- GSL : si la stratégie suppose un stop garanti, ajouter ses frais de déclenchement ; sinon, modéliser le gap possible au-delà du SL.
- Commissions : Capital.com n'en facture pas sur les CFD selon sa page de frais — vérifier à la date du test, ne pas supposer éternel.

## 2. Méthode de calcul

- Rejouer chaque trade en prix exécutables : achat à l'ask, vente au bid ; jamais au prix moyen (mid) des deux côtés.
- Si les données sont en OHLC mid, reconstruire bid/ask en ajoutant/retranchant la moitié du spread supposé, et documenter l'hypothèse.
- Appliquer le slippage dans le sens défavorable uniquement : un slippage favorable systématique est un biais.
- Comptabiliser le swap nuit par nuit dans la courbe d'équité, pas en ajustement global en fin de période.
- Exprimer le coût total en R (multiples du risque initial) : un coût moyen de 0,15 R par trade change radicalement une expectancy de 0,2 R.

## 3. Tests de sensibilité obligatoires

- Refaire le backtest avec spread doublé : si l'avantage disparaît, il n'existait pas.
- Refaire avec slippage doublé et swap majoré de 50 % : noter le point de rupture.
- Comparer les heures : un backtest qui trade la nuit ou les annonces avec un spread de pleine session est invalide.
- Présenter toujours trois lignes : brut sans coûts, net coûts réalistes, net coûts pessimistes.

## 4. Pièges fréquents

- Oublier que le swap se calcule sur le notionnel : avec un levier élevé, il peut dépasser le risque prévu sur plusieurs nuits.
- Utiliser le spread actuel pour simuler 2020 : les spreads historiques varient avec la volatilité.
- Ignorer les dividendes/ajustements sur indices et actions CFD détenus le jour du détachement.
- Croire qu'un SL « garanti » est gratuit ou qu'un SL ordinaire borne la perte en cas de gap.

## 5. Livrable attendu

- Tableau des hypothèses de coûts par instrument, daté, avec la source (page frais Capital.com consultée le jour même).
- Résultats brut/net/pessimiste côte à côte, en euros et en R.
- Conclusion explicite : l'hypothèse survit-elle aux coûts pessimistes, oui ou non, sans arrondir en sa faveur.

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

