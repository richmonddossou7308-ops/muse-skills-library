---
name: cfd-journal-trading-structure
description: "Tenir un journal de trading CFD exploitable : capture du plan avant l'entrée, exécution réelle, émotions, respect du plan, capture après sortie. À utiliser après chaque trade, réel ou démo, sans exception."
---

# CFD — Journal de trading structuré (avant / après, émotions, plan)

Sans journal, la mémoire réécrit l'histoire : les pertes deviennent « presque gagnées », les entorses au plan disparaissent. Un journal structuré, rempli au moment des faits, transforme chaque trade en donnée. Cette skill définit les champs minimaux et les règles de tenue.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Avant l'entrée (obligatoire, avant de cliquer)

- Instrument, sens, date-heure, timeframe de décision, hypothèse/stratégie nommée.
- Plan écrit : prix d'entrée visé, SL, TP, taille, risque en euros et en % (≤ 0,5 %), ratio gain/risque.
- Raison d'entrée en une phrase testable (« pullback sur support H1 avec rejet »), pas « ça va monter ».
- Capture du graphique avant, avec niveaux tracés ; état émotionnel noté 1-5 (calme → agité) et fatigue.
- Vérification : perte du jour déjà subie + risque de ce trade ≤ 1 % ; positions ouvertes < 2.

## 2. Pendant et à la sortie

- Prix et heure d'exécution réels, écart avec le plan (slippage, spread constaté).
- Toute modification en cours (SL déplacé, sortie anticipée) notée avec l'heure et la raison du moment.
- Prix/heure de sortie, résultat en euros et en R, swap/conversion éventuels.
- Capture après sortie montrant le déroulement complet.

## 3. Après : le jugement sans complaisance

- Respect du plan : oui/non par critère (entrée, taille, SL, TP, heure de session) — un trade gagnant hors plan est une faute, un perdant conforme est un bon trade.
- Émotion dominante pendant le trade (peur, euphorie, envie de se refaire) et son effet concret.
- Erreur classée : analyse, exécution, risque, émotion, ou aucune (perte normale de la stratégie).
- Une leçon actionnable maximum par trade ; les leçons vagues (« être patient ») sont interdites, écrire le geste précis.

## 4. Règles de tenue

- Remplir le « avant » avant l'ordre : un journal rempli après coup est un roman.
- Aucune suppression ni réécriture des entrées gênantes ; corriger par un ajout daté.
- Format stable (tableur ou fichier structuré) pour permettre les statistiques hebdomadaires.
- Trades démo et réels dans le même journal, colonne distincte : comparer les deux comportements est instructif.

## 5. Signaux d'alerte que le journal doit révéler

- Taille qui augmente après une perte (martingale déguisée) : arrêt immédiat et revue.
- SL élargi en cours de trade, trades hors session prévue, entrées sans capture avant.
- Émotion ≥ 4 associée à des pertes : règle personnelle à créer (pause obligatoire).
- Écart croissant entre plan et exécution : le problème est l'exécution, pas la stratégie.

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

