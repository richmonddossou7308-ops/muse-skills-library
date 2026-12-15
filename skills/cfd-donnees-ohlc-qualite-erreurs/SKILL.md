---
name: cfd-donnees-ohlc-qualite-erreurs
description: "Contrôler des données de prix CFD avant backtest : trous, doublons, fuseaux horaires, prix aberrants, changements d'instrument, bid/ask vs mid. À utiliser avant tout calcul sur historique."
---

# CFD — Qualité des données OHLC et gestion des erreurs

Un backtest ne vaut que par ses données. Un trou de données, un fuseau horaire décalé ou quelques prix aberrants suffisent à fabriquer une stratégie « rentable » imaginaire. Cette skill est le contrôle qualité préalable, avec des décisions écrites pour chaque anomalie.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Provenance et périmètre

- Source des données, instrument exact (code broker vs sous-jacent), type de prix : bid, ask ou mid — le noter, ne pas le deviner.
- Période couverte, timeframe, nombre de barres attendu vs reçu.
- Conditions d'usage de la source respectées ; aucune donnée obtenue en contournant les règles du fournisseur.
- Version du fichier figée et datée : un backtest doit être rejouable à l'identique.

## 2. Contrôles automatiques minimaux

- Horodatages strictement croissants, sans doublon ; fuseau horaire explicite et gestion des changements d'heure.
- Cohérence OHLC : bas ≤ ouverture/clôture ≤ haut sur chaque barre ; toute violation est listée.
- Trous : comparer au calendrier de session attendu ; distinguer fermetures normales (week-end, fériés) et trous anormaux.
- Prix aberrants : variations d'une barre à l'autre au-delà d'un seuil (en multiples d'ATR) listées et inspectées une à une.
- Barres à volume nul ou prix figés prolongés : signe de suspension ou de données mortes.

## 3. Décisions sur anomalies

- Ne jamais corriger silencieusement : chaque anomalie est conservée, exclue ou corrigée avec une justification écrite.
- Interpolation interdite pour fabriquer des barres tradables ; un trou reste un trou et le backtest doit le traverser honnêtement.
- Prix aberrant confirmé comme erreur de source : exclusion documentée ; douteux : tester avec et sans, présenter les deux.
- Changement de spécification d'instrument (taille de contrat, décimales, horaires) : scinder l'historique ou normaliser explicitement.

## 4. Pièges CFD spécifiques

- Historique mid utilisé comme s'il était exécutable : réintroduire le spread dans les coûts.
- Ajustements de dividendes/rollovers déjà inclus ou non selon la source : vérifier avant de comparer deux sources.
- Différences entre le flux démo, le flux réel et un fournisseur tiers : les écarts de quelques points comptent sur des SL courts.
- Heures de session du broker différentes du marché sous-jacent (ouverture anticipée, pause quotidienne).

## 5. Rapport de qualité

- Tableau : barres attendues/reçues, trous, doublons, aberrations, décisions prises.
- Verdict : données aptes au backtest, aptes avec réserves listées, ou inaptes.
- Joindre ce rapport à tout résultat de backtest présenté.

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

