---
name: cfd-position-size-0-5-percent
description: "Calcule la taille d'une position CFD pour risquer au maximum 0,5% du capital selon la distance au stop-loss et la valeur du pip, du point ou du contrat, frais inclus. Use when sizing a CFD/forex/gold/index trade, converting stop distance to lots/units/contracts, or checking that a proposed size respects a 0.5% risk cap."
---

# Taille de position CFD à 0,5 % de risque

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Entrées obligatoires

- Capital de référence (équité, pas marge libre) et devise du compte, datés.

- Prix d'entrée envisagé, stop-loss exact, sens long/short.

- Spécification de l'instrument lue sur le ticket Capital.com : taille de contrat, valeur par pip/point, pas minimal, quantité minimale, devise de cotation et taux de conversion.

- Spread courant et, si détention overnight envisagée, taux overnight long/short affiché.

## Formule

- Budget risque R = capital × 0,005. C'est un plafond, pas un objectif à atteindre.

- Distance D = |entrée − stop| exprimée en pips ou points, jamais en pourcentage seul.

- Perte par unité au stop = D × valeur monétaire d'un pip/point pour une unité, convertie en devise du compte.

- Taille brute = R / perte par unité. Arrondir ensuite AU PAS INFÉRIEUR autorisé par la plateforme, jamais au plus proche si cela dépasse R.

- Re-vérifier après arrondi : perte au stop + spread estimé + overnight prévu + conversion éventuelle ≤ R. Sinon réduire encore d'un pas.

## Exemple de contrôle (illustratif, pas un signal)

- Capital 1 000 unités de devise : R = 5. Stop à 25 pips, valeur 0,10 par pip pour la quantité de base : perte par quantité de base = 2,50, taille brute = 2 quantités de base.

- Si le pas minimal impose 2,5 quantités, la perte devient 6,25 > 5 : refuser cette taille, ne pas « arrondir » vers le haut.

- Si la quantité minimale de l'instrument donne déjà une perte > R, conclusion obligatoire : pas de trade sur cet instrument avec ce stop. Élargir le capital ou renoncer, jamais rapprocher le stop juste pour faire rentrer la taille.

## Pièges fréquents

- Confondre marge requise et risque : la marge peut être faible alors que la perte au stop dépasse largement 0,5 %.

- Utiliser la valeur du pip d'un autre broker ou d'un lot standard alors que Capital.com quote en unités/contrats selon l'instrument.

- Oublier que deux positions à 0,5 % chacune engagent 1 % au total, soit déjà le plafond journalier si les deux stops sont touchés.

- Calculer sur le solde initial au lieu de l'équité actuelle après pertes réalisées.

## Sortie attendue

- Tableau court : capital, R en devise, distance au stop, valeur pip/point, taille brute, taille arrondie au pas inférieur, perte estimée au stop frais inclus, marge requise indicative.

- Verdict explicite : CONFORME 0,5 % / NON CONFORME avec la raison chiffrée.

- Rappeler que la taille calculée ne vaut pas autorisation d'exécuter.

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

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
