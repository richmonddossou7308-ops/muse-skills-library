---
name: cfd-forex-pairs-profile
description: "Profiler une paire forex en CFD (majeures, croisés, exotiques) : spread, pip, sessions actives, sensibilité aux taux et aux publications des deux devises."
---

# CFD — Paires de devises : profil et pièges

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : choisir une paire, calculer la valeur du pip, éviter les paires trop chères en spread pour un petit capital.
- Ne pas activer pour : trader une exotique à spread énorme avec un stop de 15 pips. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Définir pip et valeur du pip pour la taille envisagée, dans la devise du compte ; vérifier sur Capital.com, ne pas réciter de mémoire.
2. Majeures (EUR/USD, GBP/USD, USD/JPY) : spreads les plus serrés, liquidité Londres/New York ; croisés (EUR/GBP) plus lents ; exotiques : spread et gaps souvent incompatibles avec 0,5 % de risque.
3. Chaque paire a deux banques centrales : lister les prochaines décisions et publications des deux côtés (ex. BCE et Fed pour EUR/USD).
4. Caractère : GBP/USD plus nerveux qu'EUR/USD, USD/JPY sensible aux taux US et au sentiment de risque, AUD/NZD liés aux matières premières et à la session asiatique.
5. Coût total = spread + financement overnight (swap) : un trade gardé plusieurs nuits sur une paire à swap négatif fort peut coûter plus que le spread initial.
6. Chiffres ronds (1,1000, 150,00) : zones d'ordres et de stops, à traiter comme des zones de liquidité.

## Exemple chiffré prudent (illustration, pas un signal)
Capital 1 000 €, risque 5 €. EUR/USD fictif : stop 22 pips, valeur du pip 0,09 € pour 0,01 lot → taille = 5/(22×0,09) ≈ 2,5 fois 0,01 lot = 0,025 lot, arrondi 0,02 lot, risque ≈ 4 €. Même calcul sur une exotique à spread 35 pips et stop 60 pips : le spread seul vaut 58 % de la distance au stop — l'espérance est détruite avant l'entrée, paire écartée.

## Critère de décision
Paire retenue seulement si spread ≤ ~10 % de la distance au stop et événements des deux devises connus.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Le forex CFD est de gré à gré : prix et spread sont ceux du courtier, élargis en news et heures creuses. Le levier forex élevé ne change pas le risque monétaire si la taille est calculée depuis le stop.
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
