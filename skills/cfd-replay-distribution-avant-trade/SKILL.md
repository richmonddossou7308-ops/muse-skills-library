---
name: cfd-replay-distribution-avant-trade
description: "Avant de présenter un plan CFD, rejouer la distribution des issues possibles du trade précis (bootstrap des bougies récentes + occurrences historiques du même setup) et rapporter TP d'abord / SL d'abord / ni l'un ni l'autre, pire cas en devise d'abord, coûts inclus. Use when evaluating one specific planned CFD trade before human validation, simulating its outcome distribution, or checking whether a setup is close to a coin flip. Not for sequence-level Monte-Carlo of past trades (cfd-monte-carlo-sequences-pertes), strategy backtests (cfd-backtest-couts-reels), or placing any order."
---

# CFD — Replay de distribution avant trade

Un plan peut sembler propre sur le graphique et rester un pile ou face une
fois les coûts payés. Cette skill rejoue le trade précis envisagé, des
milliers de fois, avant toute présentation à validation, et rapporte la
distribution des issues au lieu d'une prédiction. C'est un contrôle de
réalité, jamais un signal et jamais une promesse.

## Cadre non négociable

- Risque maximal 0,5 % du capital par trade, 1 % par jour ; stop-loss et
  take-profit obligatoires dès l'ouverture, ratio minimal 1,5R net de coûts.
- Maximum 2 positions simultanées, aucune martingale, aucun renforcement
  d'une position perdante, aucun levier ajouté pour « faire rentrer » la taille.
- Aucun ordre réel autonome : le replay prépare un plan au format
  TRADE / TAILLE / SL / TP / RAISON / INVALIDATION, avec contre-argument,
  et la validation explicite de l'utilisateur porte sur ce plan exact.
- Si la taille minimale de l'instrument dépasse le risque autorisé, refus
  net : on ne simule pas un trade qu'on n'a pas le droit de prendre.
- Pendant un test démo, le compte réel reste intouché ; le replay ne
  change ni le périmètre ni le calendrier du test.

## Entrées honnêtes, avant tout calcul

- Bougies récentes de l'instrument et de l'unité de temps du plan, source
  et horodatage nommés ; données périmées ou trouées = pas de replay.
- Règles du setup écrites avant de regarder les résultats : déclencheur,
  entrée, SL structurel ou ATR, TP, heure de sortie forcée, blackout news.
- Coûts réels du courtier : spread courant, slippage plausible, overnight
  si la détention peut traverser la nuit, conversion de devise éventuelle.
- Graine aléatoire fixée et notée, pour que le replay soit reproductible.

## Les deux replays, toujours ensemble

1. **Bootstrap de trajectoires** : tirer avec remise les variations de
   bougies récentes du même créneau horaire, reconstruire des milliers de
   fins de session simulées depuis le prix d'entrée, appliquer SL/TP et
   coûts à chaque trajectoire. Rapporter : TP d'abord %, SL d'abord %,
   ni l'un ni l'autre à la sortie forcée %, et l'espérance en R net.
2. **Occurrences historiques** : appliquer la règle exacte du setup, sans
   retouche, aux sessions passées disponibles ; compter déclenchements,
   TP d'abord, SL d'abord, ni l'un ni l'autre, en R net de coûts.
   Moins d'environ 20 occurrences : le dire, l'échantillon décrit du bruit.

Les deux doivent raconter à peu près la même histoire. Un écart fort entre
simulation et historique est un drapeau rouge : régime différent, règle
suroptimisée ou données défectueuses. On enquête, on ne choisit pas le
chiffre le plus flatteur.

## Lecture et porte PASS / BLOCK

- Pire cas en devise et en % du capital annoncé en premier, avant tout
  scénario de gain : « si le SL est touché avec slippage, perte estimée X ».
- Espérance nette ≤ 0, ou TP d'abord compatible avec un pile ou face une
  fois le ratio 1,5R et les coûts comptés : BLOCK, le plan n'est pas
  présenté comme une opportunité ; au mieux il part au journal comme
  setup rejeté, avec ses chiffres.
- PASS ne veut pas dire « bon trade » : cela veut dire seulement que la
  distribution ne disqualifie pas le plan. La décision reste humaine.
- Un stop est un plan, pas une garantie : gap ou marché rapide peut
  exécuter au-delà ; le pire cas inclut un scénario de dépassement.

## Limites à écrire dans chaque rapport

- Le bootstrap suppose que les bougies récentes décrivent la session à
  venir ; une annonce, un halt ou un régime nouveau invalident l'exercice.
- Les probabilités simulées sont conditionnelles aux données et aux règles
  choisies ; ce ne sont ni des cotes de marché ni des garanties.
- Scanner beaucoup d'instruments puis ne rejouer que le plus beau setup
  biaise tout : noter combien de setups ont été examinés avant celui-ci.
- Aucune donnée temps réel inventée : sans flux vérifié, on travaille sur
  des bougies datées et on le dit.

## Journal

Archiver chaque replay, y compris les BLOCK : instrument, session, règles,
graine, effectifs, distribution, coûts supposés, décision. Le journal en R
compare ensuite issue réelle et distribution annoncée ; un écart répété
dégrade la confiance dans la méthode, pas seulement dans le setup.
