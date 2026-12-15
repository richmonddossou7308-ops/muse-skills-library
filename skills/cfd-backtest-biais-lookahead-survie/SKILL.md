---
name: cfd-backtest-biais-lookahead-survie
description: "Détecter et éliminer les biais qui rendent un backtest CFD mensonger : lookahead (information future), biais de survie, sélection d'instruments et de périodes, repeinture d'indicateurs. À utiliser pour auditer tout backtest avant de le croire."
---

# CFD — Biais de backtest : lookahead, survie, sélection

La plupart des backtests « rentables » le sont grâce à une fuite d'information ou à un choix de périmètre fait après coup. Cette skill est un audit systématique : chaque biais connu est cherché nommément, et le backtest n'est recevable que si chaque point est tranché par une preuve, pas par une affirmation.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Lookahead : l'information future

- Signal calculé sur la clôture de la bougie mais exécuté au prix d'ouverture de la même bougie : fuite classique, exécuter à la bougie suivante.
- Indicateur centré (moyenne centrée, zigzag, pivots confirmés plus tard) : vérifier qu'à l'instant t, seules les données ≤ t sont utilisées.
- Données révisées (macro, dividendes, splits) : utiliser la valeur connue à l'époque, pas la valeur corrigée d'aujourd'hui.
- TP et SL touchés dans la même bougie : supposer le SL touché en premier (hypothèse pessimiste), sauf données tick prouvant l'ordre.
- Test simple : décaler tous les signaux d'une bougie ; si la performance s'effondre, il y avait probablement une fuite.

## 2. Biais de survie et de sélection

- Tester uniquement les instruments encore cotés aujourd'hui surestime le résultat : les marchés retirés, fusionnés ou devenus illiquides manquent.
- Choisir les 5 paires « qui marchent » après avoir essayé 30 : c'est de la sélection, le vrai échantillon est 30.
- Choisir la période de départ juste après un krach ou juste avant une tendance : documenter pourquoi cette période, avant de voir le résultat.
- Sur CFD indices/actions, vérifier les changements de composition et les ajustements de prix du fournisseur de données.

## 3. Repeinture (repainting)

- Un indicateur qui redessine le passé (fractales non confirmées, canaux recalculés) donne des signaux impossibles en réel.
- Vérifier en rejouant barre par barre : le signal vu à t doit rester identique quand on ajoute les barres suivantes.
- Captures d'écran de graphique final ≠ preuve : exiger le journal des signaux horodatés généré en rejouant l'historique.

## 4. Autres fuites discrètes

- Optimiser sur toute la période puis « tester » sur la même : ce n'est pas un test.
- Utiliser le spread ou la volatilité du jour entier pour décider d'un trade du matin.
- Remplir les données manquantes par interpolation future (forward-fill inversé).
- Ignorer les jours où l'instrument n'était pas tradable (suspension, horaires réduits, maintenance du broker).

## 5. Verdict d'audit

- Pour chaque biais : présent / absent / indéterminable, avec la vérification effectuée.
- Un seul biais majeur non corrigé suffit à classer le backtest « non probant », quel que soit son profit affiché.
- Ne jamais corriger un biais en ajustant les paramètres pour retrouver le beau résultat : corriger, puis accepter le nouveau résultat.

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

