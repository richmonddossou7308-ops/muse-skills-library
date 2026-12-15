---
name: cfd-economic-calendar-event-blackout
description: "Utiliser le calendrier économique pour imposer des fenêtres d'interdiction autour des publications majeures (CPI, NFP, FOMC, BCE, stocks pétrole) et protéger les positions ouvertes."
---

# CFD — Calendrier économique et blackout d'événements

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : préparer la journée/semaine, savoir quand ne pas trader, gérer une position avant une annonce.
- Ne pas activer pour : trader la première bougie d'une publication « parce que le chiffre est bon/mauvais ». Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Chaque matin : lister les événements du jour touchant les instruments suivis, heure WAT, consensus et précédent. Sources : calendriers publics reconnus et pages officielles (Fed, BCE, BLS, EIA) pour confirmer l'heure.
2. Classer : rouge = CPI/NFP/FOMC/BCE/taux/décisions ; orange = PMI, ventes au détail, stocks EIA ; le reste est du bruit sauf surprise extrême.
3. Blackout prudent : aucune nouvelle entrée de 30 min avant à 15–30 min après un événement rouge sur l'instrument concerné ; la première réaction est souvent inversée (whipsaw).
4. Position déjà ouverte avant un rouge : décider avant, par écrit — fermer, réduire, ou accepter le risque avec stop déjà posé en sachant que le slippage peut dépasser le stop.
5. Ce qui déplace le prix est l'écart au consensus, pas le chiffre absolu ; un « bon » chiffre déjà anticipé peut faire baisser le marché.
6. Discours de banquiers centraux : fenêtre de volatilité diffuse, traiter comme orange minimum.
7. Après l'événement : attendre une structure lisible (clôtures M15/H1) avant tout plan ; recalculer ATR et spread.

## Exemple chiffré prudent (illustration, pas un signal)
Jour de CPI US (publication 13 h 30 ou 14 h 30 WAT selon saison — à vérifier) : aucune entrée sur or/indices/EUR-USD entre 13 h et 14 h 15 WAT dans ce profil. Une position or ouverte avec +1,2R peut être fermée avant, ou gardée avec stop au point mort en acceptant qu'un gap de publication exécute le stop plus loin. Le plan s'écrit avant 13 h, pas pendant la bougie.

## Critère de décision
Journée tradable seulement si les fenêtres rouges sont connues et contournées ; un événement découvert après l'entrée est une faute de processus à journaliser.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les calendriers se trompent parfois d'heure (changements d'heure) ; les événements non programmés (géopolitique, tweet, panne) n'y figurent pas. Le blackout réduit le risque, il ne l'annule pas.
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
