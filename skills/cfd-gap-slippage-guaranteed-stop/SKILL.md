---
name: cfd-gap-slippage-guaranteed-stop
description: "Évalue le risque de gap et de slippage sur stop-loss CFD standard, et quand un stop-loss garanti Capital.com vaut sa prime. Use when a position is held over news/weekends, estimating worst-case loss beyond the stop, or comparing standard versus guaranteed stop-loss."
---

# Gap, slippage et stop garanti CFD

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Mécanique

- Stop standard : ordre déclenché au niveau, exécuté au premier prix disponible. En gap (annonce, week-end, illiquidité), l'exécution peut être nettement au-delà du stop.

- Stop garanti (GSL) Capital.com : clôture au prix exact spécifié, prime facturée seulement si déclenchée, calculée comme pourcentage × prix d'ouverture × quantité et affichée sur le ticket avant l'ouverture.

- La prime GSL fait partie de la perte maximale : perte au stop + prime + spread + overnight doivent rester ≤ 0,5 % du capital.

## Estimation du pire cas

- Scénarios chiffrés avant validation : exécution au stop, à 1,5× la distance, à 2× la distance. Si le scénario 2× casse le plafond journalier de 1 %, le dire explicitement.

- Risque de gap élevé : annonces majeures, résultats d'entreprise, week-end, actifs peu liquides, crypto en continu mais volatile, ouverture de séance.

## Quand envisager le GSL

- Position gardée pendant une annonce ou un week-end avec validation explicite, instrument sujet aux gaps, prime faible par rapport au budget risque.

- À l'inverse, payer une prime GSL sur chaque trade intraday liquide dégrade le ratio sans bénéfice proportionné : comparer en % du risque.

## Sortie attendue

- Perte estimée dans les trois scénarios, prime GSL lue sur le ticket si disponible, recommandation argumentée standard vs garanti.

- Rappel : ni le stop standard ni le GSL ne protègent d'une mauvaise thèse ; ils bornent seulement le prix de sortie.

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
