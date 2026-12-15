---
name: cfd-risk-reward-breakeven-costs
description: "Évalue le ratio risque/récompense net de frais d'un trade CFD et le taux de réussite minimal pour être à l'équilibre, avant toute validation humaine. Use when checking reward-to-risk, break-even win rate, expectancy after spread/overnight costs, or whether a target justifies the stop distance."
---

# Ratio risque/récompense et seuil de rentabilité CFD

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Calculs

- Risque net = distance entrée→stop + spread + overnight prévu + conversion, en devise du compte pour la taille retenue.

- Gain net = distance entrée→take-profit − mêmes frais. Le ratio utile est gain net / risque net, pas le ratio brut lu sur le graphique.

- Taux de réussite d'équilibre = 1 / (1 + ratio net). Exemple : ratio net 1,5 → équilibre à 40 % de trades gagnants, avant tout écart d'exécution.

- Espérance par trade = p × gain net − (1−p) × risque net, où p est un taux observé sur un échantillon documenté, jamais un taux espéré.

## Seuils de prudence du cadre

- Ratio net inférieur à 1 : refuser sauf justification écrite exceptionnelle validée par l'utilisateur, car il exige plus de 50 % de réussite rien que pour couvrir les frais et les pertes.

- Ratio net entre 1 et 1,5 : signaler la fragilité ; la moindre dégradation d'exécution casse l'équilibre.

- Un beau ratio obtenu en éloignant le take-profit au-delà d'une zone majeure ou en rapprochant le stop dans le bruit est un faux ratio : renvoyer vers cfd-stop-loss-take-profit-atr-structure.

## Erreurs à détecter

- Compter le gain brut et le risque net, ou l'inverse.

- Ignorer l'overnight sur un trade gardé plusieurs nuits : le ratio se dégrade chaque nuit, surtout en levier élevé sur notionnel.

- Présenter un taux de réussite backtesté sans taille d'échantillon, période, frais ni conditions de spread.

## Sortie attendue

- Risque net, gain net, ratio net, taux d'équilibre, et phrase explicite : « il faut gagner plus de X % des trades de ce type pour ne pas perdre, frais inclus ».

- Aucune conclusion du type « trade rentable » : seulement « ratio conforme / fragile / insuffisant » au regard des seuils ci-dessus.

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
