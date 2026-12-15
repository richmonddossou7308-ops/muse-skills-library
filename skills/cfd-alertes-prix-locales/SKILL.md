---
name: cfd-alertes-prix-locales
description: "Mettre en place des alertes de prix locales et sobres pour CFD : seuils liés au plan, anti-bruit, journal des déclenchements, aucune exécution automatique. À utiliser pour ne pas rester collé aux graphiques."
---

# CFD — Alertes de prix locales sans surveillance permanente

Regarder les graphiques en continu fatigue et pousse aux trades impulsifs. Des alertes bien choisies remplacent la surveillance : elles signalent qu'une condition du plan mérite un regard, elles ne décident rien et n'exécutent rien.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Choisir les seuils depuis le plan

- Alertes uniquement sur des niveaux écrits dans un plan ou une hypothèse en cours de test : borne de range, niveau de retest, zone de pullback.
- Une alerte = une question précise à se poser (« le retest tient-il ? »), pas un signal d'entrée.
- Limiter le nombre d'alertes actives (par ex. ≤ 6) : trop d'alertes = bruit ignoré.
- Date d'expiration pour chaque alerte ; les niveaux périmés sont supprimés, pas laissés traîner.

## 2. Anti-bruit

- Bande de tolérance ou condition de clôture plutôt que simple touche, pour éviter les déclenchements en rafale autour du niveau.
- Délai de réarmement après déclenchement ; une alerte qui sonne dix fois en une heure est mal réglée.
- Pas d'alertes pendant les heures de sommeil ou d'indisponibilité si aucune action n'est possible : elles ne créent que de la frustration.
- Tenir compte du spread : alerter sur le prix pertinent (bid ou ask selon le sens envisagé).

## 3. Réaction protocolée

- À l'alerte : ouvrir le plan écrit, vérifier les conditions d'exclusion (annonce, spread, perte du jour, positions ouvertes).
- Si les conditions ne sont pas réunies : noter « alerte sans action » et refermer, sans chercher un autre trade de substitution.
- Si elles le sont : le trade reste soumis à validation explicite complète (instrument, sens, taille, SL, TP).
- Jamais d'ordre automatique déclenché par une alerte locale.

## 4. Journal des alertes

- Consigner déclenchements, action ou non-action, et ce que le prix a fait ensuite.
- Revue hebdomadaire : quelles alertes ont été utiles, lesquelles n'ont produit que du bruit ou des impulsions.
- Ajuster les seuils sur la base de ce journal, pas sur une impression.

## 5. Outils sobres

- Alertes natives de la plateforme ou script local lisant des prix publics : aucun compte, aucune clé, aucun envoi d'ordre.
- Vérifier la fiabilité (connexion, fuseau horaire, instrument exact) par un test à seuil proche.
- Prévoir le comportement en cas de coupure : une alerte manquée ne doit jamais devenir un risque ouvert.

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

