---
name: cfd-oil-energy-profile
description: "Profiler le pétrole CFD (WTI, Brent) : stocks EIA/API, OPEP, géopolitique, écarts WTI-Brent, volatilité et risques de gap du week-end."
---

# CFD — Pétrole (WTI/Brent) et énergie : profil

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : analyser le pétrole, préparer le mercredi des stocks, comprendre un saut de prix.
- Ne pas activer pour : garder une position pétrole le week-end sans accepter explicitement le gap géopolitique. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Distinguer WTI (US, stocks Cushing, EIA) et Brent (référence internationale, mer du Nord) ; l'écart entre les deux bouge, ne pas les traiter comme identiques.
2. Rendez-vous : stocks API (mardi soir US) et EIA (mercredi, heure US à convertir en WAT et vérifier) = fenêtre de volatilité, blackout prudent autour de la publication EIA.
3. Moteurs : OPEP+, production US, demande Chine, dollar, géopolitique (détroits, sanctions) — les sauts géopolitiques arrivent souvent hors heures liquides.
4. Volatilité : ATR % élevé, mèches longues ; taille calculée depuis le stop, souvent plus petite qu'attendu pour un petit capital.
5. Vérifier sur Capital.com : échéances/rollover éventuels du CFD pétrole, financement, spread, horaires, taille min et valeur du point.
6. Week-end : le risque de gap est structurel (événements au Moyen-Orient) ; dans ce profil, fermer le vendredi ou réduire et écrire l'acceptation du gap.

## Exemple chiffré prudent (illustration, pas un signal)
Capital 1 000 €, risque 5 €. WTI fictif à 72 $, ATR H1 = 0,85 $, stop 1,10 $, valeur du point 0,10 €/unité pour 0,01 lot équivalent → taille = 5/(1,10×0,10) ≈ 45 unités d'affichage selon la convention du courtier — vérifier la convention réelle avant tout chiffre. Le mercredi EIA, si le spread passe de 0,04 $ à 0,25 $, attendre la fin du blackout plutôt que payer 6 fois le coût normal.

## Critère de décision
Pétrole tradable seulement hors fenêtre EIA/API et avec décision week-end écrite.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Le pétrole est l'instrument CFD le plus exposé aux chocs d'offre non programmés ; un stop normal ne protège pas d'un gap. Les contrats CFD peuvent avoir des dates de rollover à surveiller.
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
