---
name: cfd-trading-sessions-hours-wat
description: "Planifier les fenêtres de trading CFD selon les sessions Asie/Londres/New York converties en heure WAT (UTC+1), repérer les heures creuses, spreads élargis et risques de gap."
---

# CFD — Sessions, horaires et liquidité (heure du Bénin, WAT)

Skill originale d'analyse (lecture seule). Elle produit un plan conditionnel chiffré ou un refus motivé ; elle n'exécute rien.

## Quand activer
- Activer quand : choisir quand regarder les marchés depuis le Bénin, éviter les heures mortes, préparer une routine.
- Ne pas activer pour : trader à 2 h du matin un instrument sans liquidité, ou ignorer les changements d'heure Europe/USA. Dans ces cas, expliquer la limite et proposer l'analyse adaptée.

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
1. Convertir systématiquement en WAT (UTC+1, pas de changement d'heure au Bénin) et revérifier après chaque changement d'heure européen/américain : les écarts bougent d'1 h quelques semaines par an.
2. Repères habituels à revérifier : Londres ouvre ~8 h–9 h WAT selon saison, New York ~14 h 30–15 h 30 WAT ; le chevauchement Londres/New York concentre volatilité et liquidité sur forex, or et indices US.
3. Session asiatique : ranges fréquents sur EUR/USD, mouvements plus propres sur JPY/AUD et indices asiatiques ; spreads parfois plus larges sur les croisés.
4. Heures creuses (fin de journée US, rollover ~22 h–23 h WAT selon saison) : spreads élargis, mèches erratiques → pas d'entrée, stops déjà posés seulement.
5. Week-end : les CFD indices/forex/énergie ferment le vendredi soir et rouvrent dimanche soir/lundi ; tout plan gardé le week-end accepte un gap possible au-delà du stop.
6. Routine prudente : une fenêtre principale (ex. 9 h–11 h ou 15 h–17 h WAT), alertes de prix plutôt qu'écran permanent, journal en fin de fenêtre.
7. Vérifier les horaires exacts par instrument sur Capital.com (jours fériés US/UK/EU = liquidité réduite même si le marché est « ouvert »).

## Exemple chiffré prudent (illustration, pas un signal)
Exemple de routine : fenêtre 15 h–17 h WAT pour indices US/or (ouverture US + première heure), risque 0,5 % max, aucune nouvelle position après 16 h 45 si un événement est prévu à 17 h. Si le spread de l'or passe de 0,35 à 1,20 point à l'heure creuse, le coût d'entrée triple : sur un stop de 10 points, le spread représente alors 12 % du risque avant même que le prix bouge.

## Critère de décision
Fenêtre valide si spread proche de sa valeur habituelle, liquidité présente et aucun événement majeur dans l'heure.

## Sortie attendue
1. Biais et régime en une phrase, avec l'unité de temps de référence.
2. Zone(s) clé(s) et invalidation chiffrées.
3. Plan conditionnel complet (déclencheur, entrée envisagée, stop-loss, take-profit, taille calculée, risque en € et en %) ou verdict « pas de trade » motivé.
4. Événements et heure d'expiration du plan.
5. Rappel : validation explicite de l'utilisateur requise avant toute action sur le compte réel.

## Risques et limites
- Les horaires CFD sont ceux du courtier, pas de la bourse sous-jacente ; ils varient par instrument, saison et jour férié. Ne jamais mémoriser une heure sans la revérifier.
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
