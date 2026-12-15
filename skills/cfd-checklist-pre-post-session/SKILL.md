---
name: cfd-checklist-pre-post-session
description: "Checklists courtes et obligatoires avant et après chaque session CFD : calendrier économique, limites du jour, positions, journal, clôture propre. À utiliser à chaque session, même sans trade."
---

# CFD — Checklists pré-session et post-session

La discipline ne tient pas à la motivation mais à des rituels courts et toujours identiques. Cette skill fixe deux checklists : ouvrir la session en connaissant ses limites et son calendrier, la fermer sans rien laisser en suspens.

## Cadre non négociable (compte réel Capital.com)
- Risque maximal 0,5 % du capital par trade, perte journalière maximale 1 % : atteint ce seuil, la journée s'arrête.
- Stop-loss obligatoire dès l'ouverture, maximum 2 positions simultanées, aucune martingale, aucun renforcement d'une position perdante.
- Aucun trade autonome : chaque ordre exige une validation explicite portant sur l'instrument, le sens, la taille, le SL et le TP.
- Aucune promesse de profit : un résultat passé, simulé ou backtesté ne garantit rien pour la suite.


## 1. Pré-session (10 minutes, avant tout graphique de décision)

- État personnel : sommeil, fatigue, émotion 1-5 ; au-delà du seuil fixé, session d'observation seulement.
- Capital et limites du jour calculés : risque max par trade (0,5 %), perte jour max (1 %) en euros, positions ouvertes et leur risque cumulé.
- Calendrier économique du jour : annonces majeures sur les instruments suivis, heures notées, fenêtres d'exclusion définies.
- Hypothèses actives et niveaux d'alerte relus ; plan du jour écrit : ce qui serait tradé, ce qui ne le sera pas.
- Vérifications techniques : connexion, fuseau horaire des graphiques, spread constaté sur les instruments suivis.

## 2. Pendant la session (rappels)

- Aucune entrée sans plan écrit et capture avant ; aucune entrée dans une fenêtre d'exclusion.
- Après chaque trade : journal rempli avant de regarder le prochain graphique.
- Perte du jour atteinte ou 2 positions ouvertes : plus aucune entrée, sans exception négociable.
- Envie de se refaire détectée : pause obligatoire hors écran, notée au journal.

## 3. Post-session (à la fermeture, marché encore ouvert ou non)

- Positions restantes : chacune a un SL actif vérifié, un plan de nuit écrit (swap estimé) ou est fermée.
- Journal du jour complet : tous les trades, alertes sans action, entorses éventuelles.
- Chiffres du jour : P&L en euros et en R, respect des limites oui/non, coût de swap à venir.
- Une phrase de bilan factuelle ; les jugements sur soi attendent la revue hebdomadaire.

## 4. Jours sans trade

- La checklist s'applique aussi : un jour sans trade conforme au plan est un jour réussi.
- Noter les signaux vus et non pris : ils alimentent l'évaluation des hypothèses.
- Ne pas « rattraper » un jour calme par un trade de fin de session hors plan.

## 5. Tenue des checklists

- Format fixe coché réellement, pas récité de mémoire ; archiver avec le journal.
- Toute case sautée est notée comme telle ; les sauts répétés indiquent une checklist à raccourcir, pas à abandonner.
- Révision de la checklist uniquement en revue hebdomadaire, jamais en pleine session.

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

