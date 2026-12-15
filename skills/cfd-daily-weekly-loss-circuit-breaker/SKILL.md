---
name: cfd-daily-weekly-loss-circuit-breaker
description: "Applique un coupe-circuit de pertes CFD : arrêt à 1% de perte sur la journée et plafond hebdomadaire, calculé sur pertes réalisées et latentes. Use when checking whether trading must stop for the day/week, computing remaining loss budget, or after consecutive losing trades."
---

# Coupe-circuit perte jour 1 % et semaine CFD

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Règles du cadre

- Perte maximale du jour : 1 % du capital de référence du début de journée. Atteinte = plus aucun nouveau trade ce jour-là, sans exception négociable sur le moment.

- Plafond hebdomadaire à fixer à l'avance avec l'utilisateur (repère prudent : 2 à 3 %, soit quelques journées pleines) ; atteint = pause jusqu'à la semaine suivante et revue post-trade obligatoire.

- Le compteur inclut pertes réalisées + P&L latent des positions ouvertes + frais (overnight, conversion). Un gain latent ne « recharge » pas le budget tant qu'il n'est pas réalisé.

## Calcul en cours de journée

- Budget restant = plafond du jour − pertes nettes du jour. Un nouveau trade n'est envisageable que si sa perte au stop (≤ 0,5 %) tient dans le budget restant.

- Exemple : capital 1 000, plafond jour 10, perte réalisée 7 : budget restant 3, donc risque maximal du prochain trade 3 (0,3 %), pas 5.

- Deux stops pleins à 0,5 % = journée terminée, même si « le prochain setup est parfait ».

## Déclenchement et conduite

- À 50 % du plafond journalier consommé : alerte explicite et ralentissement (un seul trade restant au maximum, risque réduit).

- Au plafond : fermer la plateforme, noter l'état émotionnel, planifier la revue ; ne pas déposer pour relever le plafond en pourcentage d'un capital gonflé artificiellement.

- Après trois pertes consécutives même petites : pause minimale jusqu'au lendemain, car le risque comportemental dépasse le risque arithmétique.

## Sortie attendue

- État du compteur : capital de référence, plafond jour/semaine, consommé, restant, verdict TRADING AUTORISÉ / ARRÊT JOUR / ARRÊT SEMAINE.

- Rappel que le coupe-circuit protège le capital, pas l'ego : il s'applique surtout les jours où l'on veut le contourner.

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
