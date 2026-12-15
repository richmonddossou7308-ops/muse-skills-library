---
name: capital-com-account-readonly-audit
description: "Audit en lecture seule d'un compte Capital.com réel : positions ouvertes, exposition, marge, frais, historique, sans aucune action sur le compte. Use when reviewing an existing Capital.com account, checking open positions and exposure, or preparing a risk report before any new trade discussion."
---

# Audit lecture seule d'un compte Capital.com

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Règle d'or

- Lecture seule stricte : ne rien ouvrir, fermer, modifier, déposer ni retirer pendant l'audit. Toute action ultérieure exige une validation séparée et explicite.

- Ne jamais demander ni saisir mot de passe, code ou clé dans le chat ; l'utilisateur montre ou exporte les informations, ou se connecte lui-même.

## Checklist d'audit

- Identité du compte : entité Capital.com contractante, statut retail/pro, devise, levier maximal par classe d'actifs, seuils d'appel de marge et de clôture, protection solde négatif selon le contrat.

- État financier : solde, équité, P&L latent, marge utilisée/libre, niveau de marge, dépôts/retraits récents.

- Positions ouvertes : instrument, sens, taille, prix d'entrée, prix courant, stop-loss et take-profit présents ou absents, distance au stop en devise et en % d'équité, overnight déjà payé.

- Exposition agrégée : notionnel total, levier effectif, exposition par devise/secteur, positions corrélées qui reviennent au même pari.

- Historique : trades fermés récents, frais totaux (spread estimé, overnight, conversion), plus grosse perte, respect ou non des limites 0,5 %/jour 1 %/2 positions.

- Ordres en attente : ils réservent de la marge et peuvent s'activer sans nouvelle validation ; les lister avec leur risque au stop.

## Drapeaux rouges à rapporter en premier

- Position sans stop-loss, ou stop dont la perte dépasse 0,5 % de l'équité actuelle.

- Plus de deux positions, ou deux positions fortement corrélées dans le même sens.

- Niveau de marge proche des seuils d'alerte, overnight cumulé qui érode le compte, pertes du jour déjà proches de 1 %.

- Écart entre ce que l'utilisateur croit détenir et ce que le compte montre.

## Sortie attendue

- Rapport daté, chiffres sourcés de l'écran/export fourni, inconnues listées comme inconnues.

- Recommandations limitées à des constats de risque et à des options à valider par l'utilisateur ; aucune exécution pendant l'audit.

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

- Capital.com Security (en-int) https://capital.com/en-int/security-measures

- Capital.com Help, pays non disponibles https://help.capital.com/hc/en-us/articles/27040372144274-Is-Capital-com-available-in-my-country

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
