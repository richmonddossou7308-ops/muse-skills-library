---
name: cfd-support-resistance-liquidity-zones
description: "Tracer des zones (pas des lignes) de support/résistance et de liquidité probable sur CFD, les classer par force, et s'en servir pour placer stop et objectif avec une marge anti-mèche."
---

# CFD — Supports, résistances et zones de liquidité

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : placer un stop/objectif, juger si un niveau est fort, comprendre une mèche qui a balayé les stops.
- Ne pas activer pour : tracer 20 lignes, ou traiter un niveau comme un mur infranchissable. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

## Garde-fous non négociables (profil prudent, compte Capital.com réel)
- **Audit lecture seule d'abord** : analyser, mesurer, proposer un plan — ne jamais ouvrir, modifier ou fermer une position sans validation explicite de l'utilisateur portant sur le trade exact, la taille, le stop-loss et le take-profit.
- **Risque max 0,5 % du capital par trade** et **perte journalière max 1 %** : au-delà, arrêt de la journée, aucun trade de rattrapage.
- **Stop-loss obligatoire** posé avant l'entrée ; sans stop chiffré, la réponse est « pas de trade ».
- **Max 2 positions ouvertes** simultanément, corrélations comprises (deux positions corrélées = une seule exposition).
- **Interdits** : martingale, renforcement d'une position perdante, moyenne à la baisse, levier pour compenser une perte, trade sans invalidation écrite.
- **Aucune promesse de profit** : les CFD à effet de levier peuvent faire perdre tout le capital ; la majorité des comptes particuliers perdent de l'argent (avertissements AMF/ESMA et du courtier). Toute analyse est une hypothèse invalidable, pas une certitude.
- Vérifier en direct sur Capital.com avant tout plan : spread, horaires de l'instrument, marge, frais overnight, taille minimale et valeur du point — ces paramètres changent et ne se devinent pas.

## Entrées à réunir avant de conclure
- Instrument exact et unité(s) de temps ; prix actuel et heure (WAT) ; spread observé.
- Capital de référence et perte déjà réalisée aujourd'hui (budget journalier 1 %).
- Positions déjà ouvertes et leur risque au stop (max 2, corrélations comprises).
- Événements du jour touchant l'instrument ; toute donnée manquante est déclarée manquante, jamais inventée.

## Méthode
1. Partir de D1/H4 : extrêmes de la veille/semaine, zones de rejet net, départs d'impulsion. Maximum 5–7 zones sur le graphique.
2. Dessiner une bande (épaisseur ≈ 0,25–0,5 ATR de l'unité de travail), jamais un trait au centime.
3. Classer la force : nombre de tests respectés, ancienneté, confluence (chiffre rond, extrême hebdo, VWAP), violence du départ depuis la zone.
4. Polarité : une résistance cassée en clôture puis retestée devient support candidat — et inversement.
5. Liquidité : les stops s'accumulent au-delà des extrêmes évidents et des chiffres ronds ; une mèche qui les balaye puis clôture en arrière est un rejet, pas une cassure.
6. Stop : au-delà de la zone + tampon (0,3–0,5 ATR), jamais exactement sur le niveau où tout le monde met son stop.
7. Objectif : avant la zone opposée (laisser 10–20 % de la distance), car le prix se retourne souvent avant le niveau exact.

## Exemple chiffré prudent (illustration, pas un signal)
EUR/USD fictif : résistance zone 1,0920–1,0940 testée 3 fois en H4, ATR H1 = 0,0018. Vente envisagée sur rejet à 1,0930, stop à 1,0940 + 0,5×ATR ≈ 1,0949 (19 pips), objectif support 1,0850 ramené à 1,0865 (65 pips) → ratio ≈ 3,4. Si le prix clôture H1 au-dessus de 1,0940, l'idée est invalidée avant même le stop.

## Critère de décision
Zone tradable seulement si elle est visible en H4 ou plus et si le stop au-delà reste compatible avec 0,5 % de risque à la taille minimale.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Plus un niveau est testé, plus il peut finir par céder ; les zones sont des probabilités de réaction, pas des garanties. En news, le prix traverse les zones sans réagir.
- Spread, slippage, financement overnight et gaps peuvent rendre la perte réelle supérieure au risque calculé ; un stop normal n'est pas garanti.
- L'analyse technique organise des hypothèses ; elle ne démontre pas un avantage statistique. Seul un journal de trades mesuré peut le suggérer, sans garantie future.

## Sources de référence (à revérifier, ne pas copier de contenu payant)
- Capital.com : guide gestion des risques et documents d'informations clés CFD (capital.com/fr-fr/learn/risk-management) ; conditions de l'instrument dans la plateforme.
- AMF / ESMA : avertissements forex/CFD et plafonds de levier retail ; CFTC : risques du forex retail.
- Calendriers officiels : Fed (FOMC), BCE, BLS (CPI/NFP), EIA (stocks pétrole) pour les heures de publication.

## Checklist finale avant de présenter le plan
- [ ] Biais et régime écrits en une phrase.
- [ ] Zone et invalidation chiffrées, pas seulement décrites.
- [ ] Stop-loss au-delà de l'invalidation, avec tampon anti-mèche.
- [ ] Take-profit avant la zone opposée, ratio risque/rendement calculé.
- [ ] Taille déduite du stop, risque ≤ 0,5 % du capital, arrondie vers le bas.
- [ ] Perte journalière cumulée + ce risque ≤ 1 %.
- [ ] Positions ouvertes ≤ 2, corrélations vérifiées.
- [ ] Aucun événement majeur dans la fenêtre d'interdiction.
- [ ] Spread actuel proche de sa valeur habituelle.
- [ ] Heure d'expiration du plan écrite.
- [ ] Validation explicite de l'utilisateur demandée avant toute action.
