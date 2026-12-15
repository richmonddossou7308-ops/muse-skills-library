---
name: cfd-atr-volatility-stop-sizing
description: "Convertir l'ATR en distance de stop réaliste et en taille de position respectant 0,5 % de risque, comparer la volatilité entre instruments CFD et détecter les régimes anormaux."
---

# CFD — ATR, volatilité et taille de position

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : calculer une taille, placer un stop qui n'est pas dans le bruit, comparer or vs EUR/USD vs Nasdaq en volatilité.
- Ne pas activer pour : fixer la taille d'abord puis adapter le stop au budget, ou utiliser un stop fixe en points pour tous les instruments. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Relever ATR(14) sur l'unité d'exécution et sur H4 ; calculer ATR % = ATR / prix × 100 pour comparer les instruments.
2. Stop structurel d'abord (au-delà de l'invalidation), puis contrôle : si distance < 0,8 ATR, le stop est dans le bruit → élargir ou renoncer ; si > 2,5 ATR, le ratio risque/rendement devient rarement acceptable.
3. Taille = (capital × 0,5 %) / (distance de stop en points × valeur du point pour 1 unité). Arrondir toujours vers le bas.
4. Si la taille calculée est inférieure à la taille minimale Capital.com : pas de trade sur cet instrument à ce stop. Ne jamais rapprocher le stop pour « faire rentrer » la taille.
5. Régime : ATR actuel > 1,5× sa moyenne 50 périodes = volatilité extrême → diviser le risque par deux ou s'abstenir ; ATR < 0,5× = marché mort, le spread mange l'espérance.
6. Recalculer après tout événement (news) : l'ATR d'avant la publication ne décrit plus le marché d'après.

## Exemple chiffré prudent (illustration, pas un signal)
Capital 2 000 €, risque 0,5 % = 10 €. Or fictif : ATR H1 = 9 points, stop structurel à 12 points, valeur du point 0,10 €/unité → taille = 10 / (12 × 0,10) = 8,3 → 8 unités, perte au stop ≈ 9,60 € + spread. Même capital sur un indice à ATR H1 = 45 points et stop 55 points, valeur du point 0,50 €/unité → taille = 10 / 27,5 = 0,36 unité : si le minimum est 1, le trade est impossible dans le profil prudent.

## Critère de décision
Taille valide seulement si perte au stop (spread inclus) ≤ 0,5 % et perte journalière cumulée + ce risque ≤ 1 %.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- L'ATR mesure le passé récent, pas le prochain saut : un gap ou une news peut traverser le stop avec slippage (stop normal non garanti ; vérifier l'option stop garanti et son coût sur Capital.com).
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
