---
name: cfd-index-instruments-profile
description: "Profiler un CFD indice (S&P 500, Nasdaq 100, Dow, DAX, CAC) : moteur, volatilité typique, horaires, gaps d'ouverture, résultats d'entreprises et coûts, avant tout plan."
---

# CFD — Indices (US, Europe) : profil d'instrument

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : choisir entre indices, comprendre pourquoi le Nasdaq bouge plus que le S&P, préparer l'ouverture US.
- Ne pas activer pour : trader un indice sans connaître son heure d'ouverture cash ni ses grosses publications. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Identifier le sous-jacent et sa concentration : Nasdaq 100 très techno, S&P 500 large, Dow 30 valeurs pondérées par les prix, DAX exportateur et sensible à l'EUR, CAC concentré luxe/énergie.
2. Relever sur Capital.com : horaires, spread habituel, valeur du point, taille min, financement overnight, levier max de l'instrument.
3. Volatilité : ATR % quotidien et H1 ; le Nasdaq affiche durablement un ATR % supérieur au S&P — à risque égal, taille plus petite.
4. Rythme : ouverture cash US (14 h 30/15 h 30 WAT selon saison) et première heure = expansion ; milieu de séance souvent plus lent ; dernière heure = flux de clôture.
5. Gaps : résultats de mega-caps, CPI/FOMC, week-end ; un stop gardé pendant ces fenêtres peut être exécuté au-delà.
6. Dividendes et ajustements : les CFD indices peuvent subir des ajustements les jours de détachement ; vérifier les conditions du courtier plutôt que découvrir un débit.

## Exemple chiffré prudent (illustration, pas un signal)
Capital 1 500 €, risque 7,50 €. Nasdaq fictif ATR H1 = 38 points, stop 45 points, valeur du point 0,25 €/unité → taille = 7,5/(45×0,25)=0,66 unité : si le minimum est 1, impossible dans le profil. Même jour, S&P fictif stop 14 points, valeur du point 0,50 € → taille = 7,5/7 ≈ 1,07 → 1 unité, risque réel ≈ 7 €. L'instrument « plus calme » est souvent le seul compatible avec un petit capital prudent.

## Critère de décision
Indice tradable seulement si taille min × stop réaliste ≤ 0,5 % du capital et fenêtre de liquidité identifiée.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les indices CFD cotent hors heures cash avec des spreads plus larges et des prix indicatifs ; la « cassure » de 3 h du matin ne vaut pas celle de l'ouverture US.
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
