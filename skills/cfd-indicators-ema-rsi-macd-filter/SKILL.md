---
name: cfd-indicators-ema-rsi-macd-filter
description: "Utiliser EMA 20/50/200, RSI 14 et MACD comme filtres de contexte et de momentum sur CFD, avec paramètres standards figés et interdiction de les optimiser sur le passé récent."
---

# CFD — EMA, RSI, MACD en filtres (sans sur-optimisation)

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : vérifier si le momentum confirme la structure, filtrer les entrées contre-tendance, expliquer ce que mesure un indicateur.
- Ne pas activer pour : chercher « les meilleurs réglages », empiler 6 indicateurs corrélés, ou trader un croisement seul. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Paramètres figés à l'avance : EMA 20/50 (contexte H1/H4), EMA 200 D1 (régime), RSI 14, MACD 12-26-9. Tout changement exige un journal et 30 trades de test, pas une impression.
2. EMA : prix au-dessus d'une EMA 50 montante = contexte haussier ; pente plate = range, les croisements y sont du bruit.
3. RSI : > 50 = momentum plutôt haussier, < 50 baissier ; surachat (>70) en tendance forte n'est pas un signal de vente, c'est souvent la tendance elle-même.
4. Divergence RSI : prix nouveau sommet, RSI sommet plus bas = essoufflement possible, confirmation exigée par la structure (CHoCH) avant toute idée contraire.
5. MACD : histogramme = accélération/décélération du momentum ; croisement seul = retard, jamais déclencheur unique.
6. Règle de confluence : structure + niveau d'abord ; les indicateurs ne servent qu'à veto (ex. ne pas acheter si RSI H4 > 75 collé sous résistance majeure).
7. Noter dans le journal la valeur des indicateurs à l'entrée pour mesurer après coup s'ils aident vraiment.

## Exemple chiffré prudent (illustration, pas un signal)
Paire fictive : H4 prix au-dessus EMA50 montante, RSI 58, MACD histogramme positif mais en baisse depuis 3 bougies. Lecture : contexte haussier, momentum qui ralentit → attendre un repli plutôt que courir après le prix. Aucun de ces chiffres ne donne un prix d'entrée ; ils interdisent surtout l'entrée impulsive au sommet.

## Critère de décision
Filtre passé si aucun veto ; un veto = attendre, pas inverser le trade. Deux indicateurs corrélés (RSI+MACD) comptent pour un seul vote.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Tous ces indicateurs sont des transformations du prix passé : ils retardent. Sur-optimiser les périodes sur 3 mois de données crée une illusion d'avantage qui s'effondre en réel.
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
