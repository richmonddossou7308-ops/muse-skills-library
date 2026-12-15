---
name: cfd-vwap-bollinger-regime
description: "Lire le VWAP de session et les bandes de Bollinger (20, 2σ) pour distinguer tendance, range et excès statistique sur CFD intraday, sans en faire des signaux automatiques."
---

# CFD — VWAP et bandes de Bollinger : régime et excès

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : savoir si le prix est étiré, où se situe le « prix moyen » de la session, trader un range ou une tendance.
- Ne pas activer pour : vendre mécaniquement tout contact de bande supérieure en tendance forte. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. VWAP : ancrer au début de session pertinente (Londres ou New York selon l'instrument) ; prix au-dessus = acheteurs intraday en contrôle relatif, en dessous l'inverse.
2. Écart au VWAP en multiples d'ATR : au-delà de ~1,5 ATR H1, le prix est étiré, les entrées dans le sens du mouvement ont un mauvais ratio.
3. Bollinger 20/2σ : largeur des bandes = volatilité ; resserrement (squeeze) précède souvent une expansion, sans dire le sens.
4. En range identifié par la structure : rejet de bande + niveau horizontal = idée de retour vers la moyenne (bande médiane).
5. En tendance : le prix peut « marcher » le long de la bande ; vendre la bande supérieure y est contre-tendance et interdit dans ce profil sans CHoCH.
6. Sur CFD, le volume affiché est celui du courtier (tick volume), pas un volume de marché centralisé : le VWAP CFD est une approximation, à traiter comme telle.

## Exemple chiffré prudent (illustration, pas un signal)
Indice fictif en range H1 entre 5 100 et 5 160, VWAP session 5 128, bande supérieure 5 158. Rejet baissier à 5 155 avec stop 5 168 (13 points), objectif médiane/VWAP 5 130 (25 points) → ratio ≈ 1,9, envisageable en lecture seule. Même configuration mais structure H4 en HH/HL et prix au-dessus du VWAP depuis l'ouverture : le rejet de bande n'est plus un signal de vente, c'est une pause de tendance.

## Critère de décision
Idée de retour à la moyenne seulement si range confirmé par la structure ET prix étiré ET niveau horizontal en confluence.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Bollinger suppose une distribution à peu près normale des écarts : en news, le prix sort des bandes et y reste. Le VWAP dépend de l'heure d'ancrage choisie.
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
