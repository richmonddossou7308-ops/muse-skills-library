---
name: cfd-market-structure-price-action
description: "Lire la structure d'un CFD (sommets/creux, cassure de structure, changement de caractère, impulsions et corrections) pour situer le prix et définir une invalidation, sans indicateurs."
---

# CFD — Structure de marché et price action

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : analyser un graphique nu, dire si la tendance tient, repérer un retournement possible ou un faux breakout.
- Ne pas activer pour : deviner le prochain sommet, ou appliquer des figures sans niveau ni invalidation. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Marquer les swings évidents (pas chaque micro-sommet) : HH/HL = tendance haussière, LH/LL = baissière, sommets/creux alignés = range.
2. Distinguer impulsion (bougies larges, clôtures près des extrêmes, peu de chevauchement) et correction (chevauchement, bougies petites, pente faible).
3. Cassure de structure (BOS) : clôture au-delà du dernier swing dans le sens de la tendance = continuation probable, pas garantie.
4. Changement de caractère (CHoCH) : première clôture contre la tendance au-delà du dernier creux/sommet opposé = alerte, pas retournement confirmé.
5. Mesurer la taille des impulsions en ATR : une impulsion < 0,5 ATR H1 est du bruit, pas un signal.
6. Identifier où le prix est « cher » ou « bon marché » dans la dernière impulsion (moitié supérieure/inférieure) pour éviter d'acheter au plus haut.
7. Formuler l'invalidation structurelle : « biais haussier invalidé si clôture H1 sous le dernier HL à X ».

## Exemple chiffré prudent (illustration, pas un signal)
Indice fictif : H1 en HH/HL, dernier HL à 5 120, prix 5 185. Acheter à 5 185 avec stop sous 5 120 = 65 points de risque pour un objectif à 5 230 (45 points) → ratio 0,7 : refusé. Attendre un repli vers 5 135–5 145 ramène le risque à ~20 points et le ratio > 2. La structure sert d'abord à dire où ne pas entrer.

## Critère de décision
Biais seulement si la séquence de swings est lisible par un tiers sans explication. Si deux lectures opposées sont aussi défendables : neutre, pas de trade.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les étiquettes BOS/CHoCH sont rétrospectives et subjectives selon le zoom ; les faux breakouts sont fréquents autour des extrêmes évidents (liquidité).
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
