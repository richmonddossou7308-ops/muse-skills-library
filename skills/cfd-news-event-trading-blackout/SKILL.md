---
name: cfd-news-event-trading-blackout
description: "Évite le trading CFD pendant les annonces majeures : spreads élargis, slippage, gaps et stops traversés. Use when checking economic calendar events before a trade, deciding a no-trade window around central bank, inflation or employment releases, or reviewing event risk on open positions."
---

# Blackout CFD autour des annonces économiques

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Risque spécifique

- Autour des annonces majeures (banques centrales, inflation, emploi, résultats d'entreprise pour les actions CFD), le spread s'élargit, la liquidité baisse et le prix peut sauter par-dessus un stop standard.

- Un stop standard exécuté après un gap peut perdre nettement plus que les 0,5 % budgétés ; la protection solde négatif retail, si elle s'applique au compte, plafonne au solde du compte, pas à 0,5 %.

## Règle de blackout

- Pas d'ouverture de position dans la fenêtre définie à l'avance autour d'une annonce majeure touchant l'instrument (repère prudent : 30 minutes avant à 30 minutes après, à ajuster par écrit hors séance).

- Position déjà ouverte avant l'annonce : décider à froid et avec validation — réduire, fermer, ou accepter explicitement le risque de gap chiffré ; ne pas découvrir l'annonce position ouverte.

- Le « news trading » directionnel sur la première réaction est interdit dans ce cadre : c'est un pari sur le slippage, pas sur une thèse.

## Vérifications avant tout plan

- Calendrier économique du jour et du lendemain pour les devises/actifs concernés, heures converties dans le fuseau de l'utilisateur (WAT) et heure de la plateforme.

- Week-end et réouverture : risque de gap du lundi, overnight du week-end compté plusieurs jours selon l'instrument ; le chiffrer avant de garder une position le vendredi.

## Sortie attendue

- Liste des annonces pertinentes avec heures, fenêtre de blackout applicable, verdict OUVERTURE POSSIBLE / BLACKOUT.

- Si une position est ouverte pendant une annonce : perte estimée en cas de gap de 1× et 2× la distance au stop, pour décision éclairée.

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
