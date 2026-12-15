---
name: cfd-crypto-cfd-profile
description: "Profiler Bitcoin/Ethereum en CFD : volatilité extrême, cotation quasi continue, week-end, financement, écarts avec le spot et compatibilité avec un risque de 0,5 %."
---

# CFD — Crypto en CFD : profil et limites

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : analyser BTC/ETH en CFD, décider si la taille minimale est compatible avec le capital.
- Ne pas activer pour : confondre CFD crypto et détention de crypto, ou trader le dimanche soir une mèche illiquide. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Nature : CFD = exposition au prix via le courtier, pas de détention, pas de wallet, pas de transfert ; contrepartie = le courtier.
2. Volatilité : ATR % quotidien souvent plusieurs fois celui des indices ; le stop réaliste est large, donc la taille compatible avec 0,5 % est souvent inférieure au minimum → pas de trade, c'est une réponse valide.
3. Horaires : cotation quasi 24/7 selon courtier, mais liquidité faible la nuit WAT et le week-end = spreads larges et mèches ; définir une fenêtre diurne comme les autres instruments.
4. Moteurs : appétit pour le risque (corrélation fréquente au Nasdaq), dollar/taux, flux ETF et régulation, liquidations en cascade sur les plateformes spot/perp — le CFD suit ces sauts.
5. Financement overnight souvent élevé sur crypto CFD : vérifier le coût par nuit sur Capital.com avant d'envisager de garder plusieurs jours.
6. Levier crypto retail plafonné bas dans les régimes type ESMA (2:1) : vérifier le levier réel du compte, et de toute façon dimensionner depuis le stop, pas depuis le levier.

## Exemple chiffré prudent (illustration, pas un signal)
Capital 1 000 €, risque 5 €. BTC fictif à 97 000 $, ATR H1 = 650 $, stop structurel 900 $, valeur du point 0,01 €/unité → taille = 5/(900×0,01) = 0,55 unité ; si la taille minimale vaut 1 unité, le risque minimal serait 9 € = 0,9 % > profil → instrument écarté à ce capital, sans rapprocher le stop dans le bruit.

## Critère de décision
Crypto CFD seulement si taille min × stop ≥ 1 ATR reste ≤ 0,5 % et fenêtre liquide ; sinon observation et journal, pas de position.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Marché non régulé au sous-jacent, manipulations et pannes de plateformes possibles, gaps même en cotation continue lors de liquidations. Le week-end n'est pas un avantage pour un profil prudent.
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
