---
name: cfd-registre-essais-anti-overfitting
description: "Tenir un registre de tous les essais de stratégies/paramètres CFD pour mesurer le surajustement : pré-enregistrement, comptage, plateaux de paramètres, critères d'abandon. À utiliser dès la première idée testée."
---

# CFD — Registre des essais et anti-overfitting

Le surajustement ne vient pas d'un seul mauvais geste mais de l'accumulation d'essais oubliés : on retient la variante qui a marché, on oublie les quarante qui ont échoué. Un registre d'essais rend ce biais visible et mesurable.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Pré-enregistrement de chaque hypothèse

- Avant de tester : idée en une phrase, règles exactes, instruments, période, métrique de jugement, critère de réussite/échec.
- Date et version ; toute modification crée une nouvelle entrée, pas une rature.
- Distinguer exploration (on cherche) et confirmation (on teste sur données intactes) : les deux sont légitimes, les confondre ne l'est pas.

## 2. Comptage exhaustif

- Chaque combinaison de paramètres, chaque instrument essayé, chaque période regardée compte comme un essai.
- Consigner aussi les idées abandonnées après un coup d'œil au graphique : ce coup d'œil était un test.
- Le nombre total d'essais accompagne tout résultat présenté : « expectancy +0,3 R, meilleur de 120 essais » ne se lit pas comme « +0,3 R, seul essai ».

## 3. Robustesse plutôt qu'optimum

- Cartographier le voisinage des paramètres : un plateau de valeurs correctes vaut mieux qu'un pic isolé.
- Tester la stabilité par instrument et par période ; une hypothèse qui ne marche que sur un instrument et un trimestre est suspecte.
- Préférer moins de paramètres : chaque degré de liberté supplémentaire doit payer son loyer en performance hors échantillon.
- Esprit du Deflated Sharpe (Bailey, López de Prado) : corriger le résultat du nombre d'essais avant de s'enthousiasmer.

## 4. Données intactes

- Réserver une période finale jamais regardée pendant l'exploration ; elle ne sert qu'une fois.
- Si elle est consultée puis que l'hypothèse est retouchée, elle cesse d'être intacte : le registre le note et une nouvelle réserve est constituée avec le temps.
- Le paper trading constitue la réserve ultime : des données qui n'existaient pas au moment de la conception.

## 5. Abandon propre

- Critères d'abandon écrits au pré-enregistrement ; les appliquer sans renégocier après une perte.
- Archiver les hypothèses abandonnées avec leur bilan : elles évitent de retester la même idée sous un nouveau nom.
- Revue du registre en revue hebdomadaire : nombre d'essais de la semaine, dérive éventuelle vers la chasse au paramètre.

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

