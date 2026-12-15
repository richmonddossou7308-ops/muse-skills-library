---
name: capital-com-margin-effective-leverage
description: "Calcule marge requise, niveau de marge et levier effectif réel d'une ou deux positions Capital.com, et la distance jusqu'à l'appel de marge et à la clôture automatique. Use when checking margin level, effective leverage versus account equity, margin call distance, or whether leverage offered by the broker is actually being used."
---

# Marge et levier effectif sur Capital.com

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Définitions à ne pas confondre

- Levier affiché par le broker : plafond autorisé selon entité, statut retail/pro et instrument. Ce n'est pas le levier utilisé.

- Levier effectif = exposition notionnelle totale / équité du compte. C'est lui qui détermine la vitesse de perte en pourcentage du capital.

- Marge requise = notionnel × taux de marge de l'instrument. Niveau de marge = équité / marge requise totale × 100 %.

## Repères Capital.com à revérifier sur le compte

- Les pages officielles décrivent, selon entité : notification d'appel de marge vers 100 % de niveau de marge, second avertissement vers 75 %, début de clôture automatique vers 50 %.

- Ces seuils et le levier maximal dépendent de l'entité qui tient le compte et du statut client : les lire dans les conditions du compte réel, ne pas les déduire d'une page d'un autre pays.

- Protection solde négatif retail : annoncée sur la page sécurité internationale (pertes plafonnées aux fonds du compte), mais à confirmer dans le contrat de l'entité du compte ; elle n'empêche pas de perdre tout le compte.

## Contrôles avant validation

- Calculer le levier effectif du plan : avec 0,5 % de risque et un stop à 1 % du prix, le notionnel vaut environ 0,5× l'équité ; un stop à 0,2 % donne environ 2,5×. Si le levier effectif dépasse ce que le stop implique, la taille est incohérente.

- Estimer l'équité restante si le stop est touché et le niveau de marge correspondant : il doit rester très loin des seuils d'appel ; sinon la taille est trop grosse, point.

- Additionner les marges des positions ouvertes et des ordres en attente : les ordres en attente réservent aussi de la marge.

## Signaux d'alerte

- Niveau de marge qui ne tient que grâce à un gain latent non réalisé.

- Besoin de déposer pour « défendre » une position : interdit dans ce cadre, c'est un renforcement déguisé.

- Choisir le levier maximal proposé par défaut sur le ticket au lieu du levier impliqué par la taille calculée.

## Sortie attendue

- Notionnel, marge requise, niveau de marge avant/après entrée hypothétique, levier effectif, perte en % d'équité si stop touché.

- Mention explicite de l'entité et des seuils lus sur le compte, ou « seuils non vérifiés sur le compte » si l'information n'a pas été fournie.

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

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- Capital.com Pricing (en-int, consulté 2026-12-14) https://capital.com/en-int/ways-to-trade/pricing

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
