---
name: cfd-candlestick-patterns-invalidation
description: "Lire les principales figures en chandeliers (engulfing, pin bar/marteau, étoile filante, doji, inside bar) uniquement en contexte de niveau et de structure, chacune avec invalidation chiffrée."
---

# CFD — Figures en chandeliers avec invalidation

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : interpréter une bougie de rejet sur un niveau, éviter de trader une figure au milieu de nulle part.
- Ne pas activer pour : collectionner les figures rares ou trader un doji sans niveau ni tendance préalable. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Contexte d'abord : figure valable seulement sur zone H4/D1, dans le sens du biais multi-timeframe ou en rejet extrême documenté.
2. Engulfing : corps qui englobe le corps précédent, clôture dans le tiers extrême ; invalidation = clôture au-delà de l'extrême de la figure.
3. Pin bar / marteau : longue mèche de rejet (≥ 2× le corps), petit corps à l'opposé ; la mèche montre un refus de prix, pas une promesse de retournement.
4. Doji : indécision ; seul, il ne dit rien — il compte après une impulsion étirée sur un niveau.
5. Inside bar : compression ; la cassure de son range peut lancer un mouvement, mais les fausses cassures sont fréquentes : exiger clôture + retest en profil prudent.
6. Taille relative : comparer le range de la figure à l'ATR ; une figure < 0,3 ATR est insignifiante, > 2 ATR le stop devient souvent trop large pour le ratio.
7. Stop au-delà de l'extrême de la figure + tampon ; objectif au prochain niveau ; ratio ≥ 1,5 sinon on laisse passer.

## Exemple chiffré prudent (illustration, pas un signal)
Or fictif : support H4 2 640–2 648, biais H4 haussier, bougie H1 marteau : bas 2 641, clôture 2 656, ATR H1 = 8. Entrée envisagée sur retest 2 650, stop 2 638 (12 points, sous la mèche + tampon), objectif 2 678 (28 points) → ratio ≈ 2,3. Clôture H1 sous 2 640 avant l'entrée = figure invalidée, plan annulé sans regret.

## Critère de décision
Figure actionnable seulement si niveau + biais + ratio + invalidation sont tous écrits ; sinon c'est une image, pas un plan.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les statistiques de figures vendues en ligne sont rarement mesurées nettes de spread ; la même figure réussit en tendance et échoue en range. Le contexte fait la figure, pas l'inverse.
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
