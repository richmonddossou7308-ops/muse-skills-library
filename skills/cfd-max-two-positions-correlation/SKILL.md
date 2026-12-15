---
name: cfd-max-two-positions-correlation
description: "Contrôle la limite de deux positions CFD ouvertes et l'exposition corrélée qui transforme deux trades en un seul pari doublé. Use when a second position is considered, checking correlated exposure across forex pairs, gold, indices or crypto, or aggregating total risk at stops."
---

# Maximum deux positions CFD et corrélation

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Limite dure

- Deux positions ouvertes au maximum, ordres en attente susceptibles de s'activer comptés comme positions potentielles.

- Risque agrégé au stop des deux positions ≤ 1 % du capital, et chaque position ≤ 0,5 % individuellement.

## Corrélation pratique

- Même devise des deux côtés (ex. long EUR/USD et long GBP/USD = pari USD baissier doublé), or et argent, indices d'une même zone, crypto entre elles : traiter comme une seule exposition.

- En stress de marché, les corrélations montent : deux positions « différentes » peuvent perdre ensemble le même jour, précisément quand le coupe-circuit doit tenir.

- Test simple avant la seconde position : « quel événement unique fait toucher les deux stops ? » Si la réponse est facile, réduire la taille totale comme s'il s'agissait d'un seul trade de 0,5 %.

## Hedging et positions opposées

- Long et short sur le même instrument ne réduisent pas le risque dans ce cadre : ils paient deux spreads et deux overnights ; les signaler comme coût sans bénéfice clair.

- Une position opposée sur un actif corrélé n'est pas une couverture fiable pour un particulier : préférer réduire ou fermer, avec validation.

## Sortie attendue

- Tableau des positions : instrument, sens, risque au stop en %, facteur commun éventuel, risque agrégé.

- Verdict : seconde position compatible / corrélation excessive / limite atteinte, avec la taille maximale encore admissible si elle existe.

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

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- Capital.com Pricing (en-int, consulté 2026-12-14) https://capital.com/en-int/ways-to-trade/pricing

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
