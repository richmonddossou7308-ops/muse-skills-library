---
name: cfd-chart-reading-screenshot-audit
description: "Auditer une capture de graphique CFD envoyée par l'utilisateur : identifier ce qui est visible, ce qui manque, structure, niveaux, indicateurs, et conclure par un plan conditionnel ou un refus motivé."
---

# CFD — Lecture de graphique / capture : audit structuré

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : l'utilisateur envoie une capture Capital.com/TradingView et demande « tu en penses quoi ? ».
- Ne pas activer pour : inventer des prix illisibles sur la capture, ou donner un ordre d'achat/vente à partir d'une seule image. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Inventaire honnête : instrument, unité de temps, échelle de prix, indicateurs visibles, heure — tout élément illisible est déclaré illisible, jamais deviné.
2. Demander ce qui manque si nécessaire : unité supérieure (H4/D1), prix actuel, spread, événement du jour ; une capture M5 seule ne suffit pas à un plan prudent.
3. Lecture en ordre fixe : régime (tendance/range), structure (swings), zones proches, position du prix dans le range, momentum visible, extension (distance au dernier niveau en ATR estimé).
4. Deux scénarios maximum, chacun conditionnel : « si rejet confirmé sur la zone X avec clôture…, alors plan possible avec stop… ; si clôture au-delà de Y, idée invalidée ».
5. Chiffrer le risque avec le capital et la valeur du point fournis par l'utilisateur ; sans ces données, donner la formule et un exemple fictif étiqueté comme tel.
6. Conclure par un verdict clair : plan conditionnel complet, attendre (et quoi), ou pas de trade (et pourquoi) — jamais un « ça va monter ».
7. Rappeler que la capture est un instantané : le prix a bougé depuis, vérifier en direct avant toute décision.

## Exemple chiffré prudent (illustration, pas un signal)
Capture fictive : Nasdaq M15 en hausse verticale, prix collé sous l'extrême de la veille, RSI visible à 78, aucun H4 fourni. Audit : régime M15 haussier étiré, résistance majeure au-dessus, momentum en excès, contexte supérieur inconnu → verdict « pas d'achat ici » ; conditions pour reconsidérer : repli sur support M15/H1 ou cassure H1 clôturée + retest, avec stop et taille recalculés. Aucun prix inventé : seuls les niveaux lisibles sont cités.

## Critère de décision
Audit réussi si l'utilisateur sait quoi attendre, à quel niveau l'idée meurt, et quel risque monétaire serait engagé — ou pourquoi on ne fait rien.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Une capture peut être cadrée pour flatter une idée (zoom, indicateurs choisis) ; l'audit doit signaler ce biais possible et demander l'unité supérieure.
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
