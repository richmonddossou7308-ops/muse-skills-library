---
name: cfd-trade-plan-human-validation
description: "Présente un plan de trade CFD complet dans un format fixe pour validation humaine explicite : trade, taille, stop-loss, take-profit, raison, invalidation, coûts et risques. Use when proposing any CFD trade for approval, formatting a trade plan, or checking that an approval covers the exact trade, size, stop and target."
---

# Plan de trade CFD à validation humaine

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Format exact obligatoire

- TRADE : instrument, sens (long/short), type d'ordre, prix d'entrée ou zone, validité temporelle du plan.

- TAILLE : quantité en unités/contrats/lots selon le ticket, notionnel, marge requise, levier effectif.

- STOP-LOSS : prix exact, distance, perte estimée en devise et en % du capital (≤ 0,5 %, frais inclus).

- TAKE-PROFIT : prix exact, gain estimé net de frais, ratio risque/récompense net.

- RAISON : thèse en 2-3 phrases, niveau/structure/événement qui la soutient, unité de temps.

- INVALIDATION : ce qui prouve la thèse fausse avant même le stop, et conduite prévue (sortie manuelle à valider, ou stop seul).

- COÛTS : spread courant, overnight par nuit si détention possible, conversion éventuelle.

- CONTEXTE COMPTE : positions déjà ouvertes, risque déjà engagé, perte du jour, marge après entrée.

## Règles de validation

- Un « ok » vague ne suffit pas : la validation doit porter sur ce plan précis (trade + taille + stop + take-profit). Tout changement de prix, taille ou stop après validation = nouveau plan à revalider.

- Le plan expire : si le prix sort de la zone, si une nouvelle majeure tombe, ou si le délai de validité passe, il ne doit pas être exécuté sans réactualisation.

- Présenter aussi le scénario de perte en premier, avant le scénario de gain, avec la phrase : « si le stop est touché, perte estimée X, soit Y % du capital ».

## Refus de présenter un plan

- Données périmées, spread anormalement élargi, annonce majeure imminente sur l'instrument, limite journalière déjà atteinte, deux positions déjà ouvertes.

- Raison qui se résume à un signal copié, une rumeur ou une envie de se refaire après une perte.

## Sortie attendue

- Le plan au format ci-dessus, sans section manquante, terminé par la question explicite de validation ou de refus.

- Aucune formulation de promesse : probabilités et scénarios, jamais de certitude de gain.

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

- AMF, CFD risques https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/forex-options-binaires-un-marche-fuir/forex-options-binaires-trading-haut-risque

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
