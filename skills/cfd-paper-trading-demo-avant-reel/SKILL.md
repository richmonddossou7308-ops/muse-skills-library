---
name: cfd-paper-trading-demo-avant-reel
description: "Protocole de paper trading CFD avant tout argent réel : échantillon fixé d'avance, règles identiques au réel, critères de passage/échec écrits, limites de la démo. À utiliser pour valider une hypothèse après le backtest."
---

# CFD — Paper trading / démo avant réel : protocole de passage

Le backtest dit ce qui se serait passé ; le paper trading dit si l'utilisateur exécute réellement le plan, en temps réel, avec des spreads vivants. C'est l'étape qui sépare une hypothèse d'un risque réel, et elle ne vaut que si ses règles sont aussi strictes que celles du réel.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Cadre fixé avant de commencer

- Hypothèse unique, règles écrites versionnées ; toute modification relance le compteur d'échantillon.
- Échantillon cible fixé d'avance (ex. 30 à 50 trades) et durée minimale couvrant plusieurs régimes.
- Même risque fictif que le réel visé : 0,5 % par trade, 1 % par jour, max 2 positions, SL obligatoire.
- Mêmes heures de session et mêmes exclusions (annonces, spread) qu'en réel.

## 2. Exécution fidèle

- Ordres passés en démo au moment du signal, pas reconstitués le soir sur le graphique.
- Journal complet identique au journal réel, captures avant/après, émotions notées.
- Signaux manqués ou non pris consignés avec la raison : ils font partie du résultat d'exécution.
- Aucun « trade de revanche » en démo : les mauvaises habitudes prises en démo migrent en réel.

## 3. Limites connues de la démo

- Pas d'argent réel = pas de peur ni d'euphorie réelles : le comportement réel sera différent, souvent pire.
- Exécution démo parfois plus favorable (slippage, requotes) que le réel : appliquer une pénalité de coûts dans l'analyse.
- La démo valide l'exécution et la logique, pas la rentabilité future.

## 4. Critères de passage / échec (écrits d'avance)

- Passage : expectancy nette positive ou proche de zéro avec respect du plan ≥ seuil fixé, drawdown supportable, aucune entorse aux limites de risque.
- Échec : entorses répétées, expectancy franchement négative, ou incapacité à suivre les règles — retour au travail, pas passage en réel « pour voir ».
- Résultat ambigu = prolonger l'échantillon, pas trancher en faveur du réel.
- Le passage en réel, s'il a lieu, commence au risque minimal et reste soumis à validation explicite de chaque trade.

## 5. Trace

- Rapport de fin de paper : chiffres, erreurs dominantes, décision et sa justification.
- Archiver la version des règles testée ; toute évolution ultérieure est une nouvelle hypothèse.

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

