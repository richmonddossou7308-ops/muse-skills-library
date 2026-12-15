---
name: cfd-multi-timeframe-bias-plan
description: "Construire un plan CFD prudent en trois écrans : biais directionnel sur l'unité supérieure, zone d'intérêt sur l'unité intermédiaire, déclencheur et invalidation sur l'unité d'exécution, sans jamais laisser la petite unité renverser le biais."
---

# CFD — Plan multi-timeframe (biais, zone, déclencheur)

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : l'utilisateur demande « dans quel sens regarder EUR/USD / l'or / un indice », un plan avant session, ou si un graphique M15 contredit le H4.
- Ne pas activer pour : une prédiction de prix, un signal d'achat/vente immédiat, ou un timeframe unique sans contexte supérieur. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Choisir le trio selon l'horizon : swing D1→H4→H1 ; intraday H4→H1→M15 ; éviter M1/M5 en profil prudent (bruit, spread dominant).
2. Écran 1 (biais) : noter structure (HH/HL ou LH/LL ou range), dernier niveau majeur, position du prix dans le range hebdomadaire. Verdict en un mot : haussier, baissier ou neutre.
3. Écran 2 (zone) : repérer la zone où le biais devient actionnable (support/résistance, ancien extrême, retest) et la distance en ATR jusqu'à cette zone.
4. Écran 3 (déclencheur) : définir à l'avance le signal d'exécution acceptable (clôture de bougie, rejet, cassure-retest) et le point d'invalidation exact.
5. Si les écrans se contredisent (biais H4 haussier, prix collé sous résistance D1) : verdict « attendre », pas de forçage.
6. Chiffrer : entrée envisagée, stop au-delà de l'invalidation, objectif = prochain niveau, ratio risque/rendement ≥ 1,5 sinon abandon.
7. Écrire le plan en 5 lignes maximum avec heure d'expiration du plan (fin de session ou événement).

## Exemple chiffré prudent (illustration, pas un signal)
Capital fictif 1 000 € → risque max 5 €/trade. Or H4 haussier (HH/HL), zone d'achat 2 640–2 650, déclencheur M15 = rejet haussier confirmé, stop 2 632, objectif 2 675. Distance stop ≈ 13 points ; si 1 point = 0,10 € pour la taille minimale, taille = 5 / (13 × 0,10) ≈ 3,8 unités → arrondir à 3. Ratio ≈ (2 675−2 645)/(2 645−2 632) ≈ 2,3. Chiffres d'illustration : vérifier valeur du point et taille min réelles sur Capital.com.

## Critère de décision
Plan valide seulement si biais, zone et déclencheur pointent dans le même sens ET ratio ≥ 1,5 ET aucun événement majeur imminent. Sinon : « pas de trade » est une décision complète.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Le multi-timeframe ne prédit rien : il évite surtout de trader contre le flux dominant. Trop d'écrans = paralysie ; trois suffisent.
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
