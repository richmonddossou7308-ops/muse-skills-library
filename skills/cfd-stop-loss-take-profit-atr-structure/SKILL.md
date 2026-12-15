---
name: cfd-stop-loss-take-profit-atr-structure
description: "Place stop-loss et take-profit CFD à partir de la structure de prix (supports, résistances, invalidation) et de la volatilité ATR, sans stop arbitraire en pips fixes. Use when deciding where a stop-loss/take-profit belongs, checking if a stop is inside normal noise, or validating SL/TP against ATR and market structure."
---

# Stop-loss et take-profit CFD : ATR et structure

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Principe

- Le stop marque l'invalidation de l'idée, pas le montant qu'on accepte de perdre : la taille s'ajuste ensuite au stop (voir cfd-position-size-0-5-percent), jamais l'inverse.

- Un stop placé dans le bruit ordinaire se fait toucher sans que l'idée soit fausse ; un stop trop loin dégrade le ratio risque/récompense.

## Méthode structure d'abord

- Identifier le niveau qui invalide : dernier swing opposé, borne de range cassée, support/résistance testé, plus une marge tampon au-delà du niveau (quelques pips/points ou fraction d'ATR).

- Pour un long : stop sous le creux/structure ; pour un short : stop au-dessus du sommet/structure. Noter le niveau et pourquoi il invalide.

- Take-profit sur la première zone opposée réaliste (résistance/support, borne de range, extension mesurée), pas sur un chiffre rond espéré.

## Contrôle ATR

- Relever l'ATR de l'unité de temps du trade (ex. ATR14) et comparer : distance au stop en multiples d'ATR.

- Repère de prudence : un stop inférieur à environ 0,5×ATR de l'unité de temps est souvent dans le bruit ; au-delà de 2×ATR, vérifier que le take-profit reste atteignable et que la taille reste ≥ minimum.

- L'ATR ne choisit pas le stop à la place de la structure : il sert de test de cohérence. Si structure et ATR se contredisent fortement, conclure « pas de trade propre » plutôt que forcer.

## Spread et exécution

- Mesurer les distances depuis le prix réellement exécutable : ask pour entrer long / bid pour sortir, et inversement en short. Le spread consomme une partie du ratio.

- Un stop standard n'est pas garanti : gap ou slippage peuvent exécuter au-delà (voir cfd-gap-slippage-guaranteed-stop).

- Ne jamais déplacer un stop en l'éloignant après l'entrée ; le resserrer seulement selon une règle écrite avant l'entrée.

## Sortie attendue

- Entrée, stop, take-profit avec pour chacun : niveau, justification structurelle, distance en pips/points et en multiples d'ATR.

- Ratio risque/récompense brut et net de spread. Si le take-profit exige de traverser une zone majeure sans raison, le signaler comme défaut bloquant.

## Procédure pas à pas
1. Dater l'analyse et noter le fuseau horaire utilisé pour toutes les heures citées.
2. Identifier l'instrument exact et sa devise de cotation sur le ticket Capital.com.
3. Relever le spread courant, pas le spread « à partir de » des pages marketing.
4. Vérifier l'état du compte : équité, positions ouvertes, risque déjà engagé.
5. Contrôler la perte déjà réalisée aujourd'hui par rapport au plafond de 1 %.
6. Vérifier le calendrier des annonces touchant l'instrument sur 24 heures.
7. Appliquer la méthode de ce skill avec les chiffres relevés, sans les arrondir en sa faveur.
8. Arrondir toute taille au pas inférieur autorisé par la plateforme.
9. Recalculer le risque final après arrondi, frais et conversion inclus.
10. Comparer le résultat aux limites durables : 0,5 % par trade, stop obligatoire, deux positions maximum.
11. Écrire le scénario de perte en premier, en devise et en pourcentage du capital.
12. Écrire ensuite seulement le scénario de gain, net de tous les frais estimés.
13. Nommer explicitement ce qui invalide l'idée avant même le stop-loss.
14. Signaler toute donnée manquante, périmée ou lue sur une autre entité Capital.com.
15. Conclure par un verdict clair : conforme, fragile, ou refusé, avec la raison chiffrée.
16. Ne jamais transformer ce verdict en exécution sans validation explicite du plan complet.

## Cas limites à traiter explicitement
- Capital très petit : la quantité minimale peut déjà dépasser 0,5 % de risque ; conclure alors à l'absence de trade, pas à un stop rapproché.
- Spread élargi hors heures liquides : refaire le calcul avec le spread réel ou différer l'analyse.
- Devise du compte différente de la devise de cotation : intégrer la conversion de 0,7 % retail annoncée.
- Position gardée la nuit ou le week-end : chiffrer l'overnight sur le notionnel complet.
- Annonce majeure proche : appliquer le blackout et le risque de gap au-delà du stop.
- Deuxième position corrélée à la première : agréger le risque comme un seul pari.
- Perte du jour déjà entamée : le budget restant borne le risque du prochain trade.
- État émotionnel dégradé après perte ou gain : pause, aucun plan présenté dans l'instant.

## Garde-fous non négociables
- Compte réel : aucun ordre, aucune modification, aucun dépôt/retrait sans validation explicite de l'utilisateur portant sur le trade exact, sa taille, son stop-loss et son take-profit.
- Risque maximal 0,5 % du capital par trade, stop-loss obligatoire, perte du jour plafonnée à 1 %, deux positions ouvertes au maximum.
- Aucune martingale, aucun renforcement d'une position perdante, aucune promesse de profit. Les CFD à levier peuvent faire perdre tout le capital du compte.
- Si une donnée nécessaire manque ou date d'avant la séance en cours, s'arrêter et la demander au lieu de l'estimer silencieusement.

## Sources et limites

- Capital.com Pricing (en-int, consulté 2026-12-14) https://capital.com/en-int/ways-to-trade/pricing

- AMF, CFD risques https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/forex-options-binaires-un-marche-fuir/forex-options-binaires-trading-haut-risque

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
