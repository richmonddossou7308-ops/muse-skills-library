---
name: cfd-post-trade-review-journal
description: "Revue post-trade CFD structurée : respect du plan, exécution, frais réels, erreurs de processus versus résultat, statistiques honnêtes. Use after closing a CFD trade, for weekly review, journaling entries/exits, or analysing whether losses come from strategy, sizing, costs or discipline."
---

# Revue post-trade et journal CFD

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Fiche par trade

- Plan initial (raison, entrée, taille, stop, take-profit, invalidation) recopié tel que validé, puis exécution réelle : prix, heure, spread constaté, slippage.

- Résultat net en devise et en multiple de R (risque initial) : +1,5R, −1R, etc. Le R rend les trades comparables malgré des tailles différentes.

- Frais réels : spread, overnight total, conversion, prime GSL éventuelle ; écart avec l'estimation du plan.

- Respect du processus : taille conforme, stop jamais élargi, pas de renforcement, limites jour/semaine respectées, état émotionnel noté.

## Lecture honnête

- Un trade gagnant qui a violé les règles est une mauvaise exécution chanceuse ; un trade perdant conforme au plan est un coût normal de la méthode. Classer les deux séparément.

- Statistiques seulement sur échantillon suffisant et période complète : nombre de trades, taux de réussite, gain/perte moyens en R, espérance en R, pire série, frais totaux.

- Ne jamais conclure « stratégie rentable » sur quelques trades ; présenter l'incertitude et la taille d'échantillon.

## Revue hebdomadaire

- Comparer pertes par cause : thèse fausse, stop dans le bruit, coûts, annonces, discipline. Une seule correction prioritaire à la fois.

- Vérifier les plafonds : jours où le coupe-circuit a été approché ou franchi, positions corrélées, overnights évitables.

- Décider à froid : continuer, réduire le risque par trade, pause, ou retour au compte démo pour retravailler un point précis.

## Sortie attendue

- Fiche de revue remplie, verdict processus CONFORME / ÉCART (lequel), leçon unique et action concrète pour le prochain trade.

- Aucune réécriture de l'histoire : le plan d'origine reste la référence, même s'il paraît naïf après coup.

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
