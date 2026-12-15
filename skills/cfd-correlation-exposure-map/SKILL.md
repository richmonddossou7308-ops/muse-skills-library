---
name: cfd-correlation-exposure-map
description: "Cartographier les corrélations entre positions CFD (indices, forex, or, pétrole, crypto) pour éviter de doubler la même exposition sous deux noms différents."
---

# CFD — Corrélations et exposition réelle du portefeuille

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : avant d'ouvrir une 2e position, vérifier si elle double la première, comprendre pourquoi tout bouge ensemble un jour de stress.
- Ne pas activer pour : additionner des positions « diversifiées » qui sont le même pari (long Nasdaq + long S&P + long BTC le même jour). Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Lister les expositions en risque monétaire (perte au stop), pas en nombre de positions : deux trades à 0,5 % corrélés = 1 % sur la même idée.
2. Familles typiques à vérifier, jamais à supposer figées : indices US entre eux (S&P/Nasdaq/Dow), EUR/USD vs DXY inverse, or vs taux réels/USD, pétrole vs CAD/NOK, crypto vs appétit pour le risque (Nasdaq).
3. Mesurer plutôt que réciter : corrélation des rendements quotidiens sur 60–90 jours si les données sont disponibles ; sinon, raisonnement par facteur commun écrit noir sur blanc.
4. Règle prudente : somme des risques corrélés (même facteur) ≤ 0,5 % ; total toutes positions ≤ 1 % de perte journalière potentielle.
5. En stress, les corrélations montent vers 1 : la diversification apparente disparaît au pire moment ; tester le scénario « tout part contre moi le même jour ».
6. Couverture (hedge) CFD : coûte le spread des deux côtés et le financement ; dans ce profil, fermer/réduire est presque toujours plus propre que hedger.

## Exemple chiffré prudent (illustration, pas un signal)
Positions envisagées : long Nasdaq risque 5 €, long S&P 500 risque 5 €, capital 1 000 €. Les deux indices partagent le même facteur (actions US, taux) : exposition réelle ≈ 10 € = 1 % sur une seule idée, soit le double du risque par trade et la totalité du budget journalier. Décision conforme au profil : une seule des deux, ou chacune à 2,5 € de risque.

## Critère de décision
2e position autorisée seulement si facteur différent démontré ou risque total du facteur ≤ 0,5 %.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les corrélations changent de signe selon le régime (or parfois refuge, parfois vendu pour liquidité). Une corrélation passée n'est pas une loi.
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
