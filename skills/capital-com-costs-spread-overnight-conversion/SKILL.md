---
name: capital-com-costs-spread-overnight-conversion
description: "Estime le coût complet d'un trade CFD Capital.com : spread dynamique, financement overnight sur notionnel, conversion de devise 0,7% retail et prime de stop garanti éventuelle. Use when estimating total trading costs, overnight swap drag, currency conversion markup, or cost as a percentage of the 0.5% risk budget."
---

# Coûts Capital.com : spread, overnight, conversion

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Composantes officielles

- Spread : différence bid/ask, dynamique selon conditions de marché ; moitié payée à l'entrée, moitié à la sortie. Aucune commission de trading annoncée, le spread est le coût principal.

- Overnight (swap) : ajustement d'intérêt quand la position reste ouverte la nuit, calculé sur la valeur notionnelle complète, pas sur la marge. Payé ou reçu selon sens et taux.

- Formule publiée : frais journalier de la plateforme 4 % par an (0,01111 %/jour en convention 360 pour USD/EUR/CHF/JPY, 0,01096 %/jour en 365 pour GBP/CAD/SGD) plus ou moins le taux de référence de la devise (ex. SOFR, SONIA).

- Positions 1:1 sans levier : en général pas d'overnight, sauf exceptions listées (gaz naturel, cacao US, VIX, paires TRY notamment).

- Conversion : 0,7 % du taux spot pour les clients retail quand la devise de l'instrument diffère de celle du compte (P&L réalisé, overnight, dividendes, prime GSL).

- Stop garanti (GSL) : prime = pourcentage × prix d'ouverture × quantité, facturée seulement si déclenchée, visible sur le ticket.

## Méthode d'estimation

- Relever sur le ticket au moment de l'analyse : spread courant, taux overnight long et short de l'instrument, devise de cotation vs devise du compte. Les taux d'exemple des pages publiques ne remplacent pas ceux du ticket.

- Coût aller-retour estimé = spread en devise + overnight × nombre de nuits prévues + conversion sur le P&L et l'overnight si devises différentes + prime GSL si choisie.

- Exprimer le coût en % du budget risque 0,5 % et en % du gain visé au take-profit. Un coût qui mange une part importante du risque impose de réduire la fréquence ou de renoncer.

## Pièges

- Croire « sans commission » = sans frais : spread élargi hors heures liquides et overnight sur notionnel dominent vite.

- Garder un CFD crypto ou un indice en levier plusieurs nuits sans chiffrer l'overnight cumulé (les exemples officiels montrent des taux journaliers élevés sur certains actifs).

- Comparer un spread « à partir de » marketing au spread réel du ticket à l'heure du trade.

## Sortie attendue

- Détail ligne par ligne : spread, overnight par nuit et total prévu, conversion, GSL éventuelle, total en devise et en % du risque.

- Date/heure des taux relevés et mention qu'ils sont dynamiques : à relire sur le ticket avant toute validation.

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

- Capital.com Security (en-int) https://capital.com/en-int/security-measures

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
