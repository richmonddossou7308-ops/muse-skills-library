---
name: cfd-revue-hebdomadaire-stats
description: "Faire la revue hebdomadaire d'un journal CFD : statistiques par stratégie/session/émotion, respect du plan, erreurs récurrentes, une seule correction à la fois. À utiliser chaque semaine, marché fermé, à froid."
---

# CFD — Revue hebdomadaire : statistiques et décisions

La revue hebdomadaire transforme le journal en décisions. Elle se fait à froid, chiffres d'abord, impressions ensuite, et se termine par au plus une ou deux corrections testables la semaine suivante — pas par un nouveau système.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Chiffres de la semaine (d'abord, sans commenter)

- Nombre de trades, expectancy en R, profit factor, plus gros gain/perte, drawdown de la semaine.
- Respect des limites : risque par trade ≤ 0,5 %, perte jour ≤ 1 %, max 2 positions, SL toujours présent.
- Taux de respect du plan global et par critère (entrée, taille, sortie).
- Coûts totaux de la semaine : spread estimé, swap, conversion — en euros et en R.

## 2. Découpages qui informent

- Par stratégie/hypothèse : laquelle gagne, laquelle saigne, avec les effectifs (ne pas conclure sous ~10 trades par case).
- Par session/heure : certains créneaux concentrent-ils les pertes ou les entorses ?
- Par état émotionnel noté avant l'entrée : le P&L des trades pris agité vs calme.
- Par type d'erreur classée au journal : la catégorie dominante est la priorité.

## 3. Lecture honnête

- Distinguer variance normale et faute : une semaine perdante conforme au plan n'appelle aucune correction de stratégie.
- Chercher le trade qui fausse tout : recalculer sans le meilleur et sans le pire.
- Comparer démo et réel si les deux existent : écart de comportement = problème d'exécution/émotion.
- Vérifier la corrélation des positions : deux positions corrélées = un risque double déguisé.

## 4. Décisions (maximum deux)

- Une correction d'exécution précise et mesurable (ex. « aucune entrée 30 min avant annonce majeure »).
- Éventuellement une question d'hypothèse à tester en backtest/paper, pas en réel directement.
- Écrire ce qui ne change pas : la stabilité du plan fait partie de la méthode.
- Si les limites de risque ont été enfreintes : la décision est un durcissement (pause, taille réduite), jamais une augmentation.

## 5. Trace

- Revue datée archivée avec les chiffres, pour comparer les semaines entre elles.
- Reprendre la correction de la semaine précédente : appliquée ? effet mesuré ?
- Aucune conclusion de rentabilité sur une semaine : agréger sur 4 semaines minimum avant de juger une hypothèse.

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

