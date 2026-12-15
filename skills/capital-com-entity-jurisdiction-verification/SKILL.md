---
name: capital-com-entity-jurisdiction-verification
description: "Vérifie quelle entité Capital.com tient le compte, quel régulateur s'applique, levier retail, protection solde négatif et disponibilité pays, sans supposer depuis le Bénin. Use when checking which Capital.com entity/regulator applies, whether Benin residents are served and under what protections, or before relying on leverage/negative-balance claims."
---

# Vérification entité et juridiction Capital.com

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Pourquoi l'entité décide de tout

- Capital.com opère via plusieurs entités régulées différemment (UE/CySEC, Royaume-Uni/FCA, Australie/ASIC, Bahamas/SCB, EAU notamment). Levier maximal retail, protections et voies de recours dépendent de l'entité du contrat, pas de la marque.

- Les plafonds ESMA/AMF (levier 30:1 à 2:1 selon sous-jacent, clôture à 50 % de marge, protection solde négatif) s'appliquent aux clients retail dans l'UE/France ; ils ne suivent pas automatiquement un compte ouvert auprès d'une entité hors UE.

## Ce qui a été vérifié sur sources officielles (2026-12-14)

- La page d'aide officielle listant les pays où Capital.com n'est pas disponible ne mentionne pas le Bénin dans la liste consultée.

- Des pages officielles du programme international (entité Bahamas, Capital Com Online Investments Ltd, licence SCB SIA-F245) listent le Bénin parmi les pays éligibles de ce programme.

- La page sécurité internationale annonce, pour les clients retail de cette entité, des fonds ségrégués et une protection solde négatif (solde ne pouvant passer sous zéro), avec un avertissement indiquant qu'environ 80,96 % des comptes retail perdent de l'argent sur CFD chez ce fournisseur au moment de la consultation.

- Ces éléments ne prouvent pas l'entité du compte réel de l'utilisateur : seul son contrat/accord client et l'écran du compte le prouvent.

## Vérification à faire sur le compte

- Nom exact de l'entité contractante, numéro de licence et régulateur, statut retail ou professionnel, pays de résidence déclaré.

- Levier maximal par classe d'actifs, seuils d'appel de marge et de clôture automatique, clause de protection solde négatif, fonds ségrégués, mécanisme de plainte et d'indemnisation éventuel.

- Ne jamais demander de passer en statut professionnel pour obtenir plus de levier : cela retire des protections retail.

## Sortie attendue

- Fiche entité remplie depuis le contrat du compte, ou liste précise des points non vérifiés.

- Interdiction d'affirmer « tu es protégé par l'ESMA/AMF » ou un levier précis tant que l'entité n'est pas lue sur le compte réel.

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

- Capital.com Help, pays non disponibles https://help.capital.com/hc/en-us/articles/27040372144274-Is-Capital-com-available-in-my-country

- Capital.com Security (en-int) https://capital.com/en-int/security-measures

- ESMA, mesures CFD retail https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options

- AMF, CFD risques https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/forex-options-binaires-un-marche-fuir/forex-options-binaires-trading-haut-risque

- Les frais, spreads, taux overnight, leviers et seuils sont dynamiques et dépendent de l'entité du compte : relire le ticket et le contrat du compte réel avant toute validation. Les exemples chiffrés de ce skill sont illustratifs, pas des signaux.

- Avertissement régulateurs : la majorité des comptes retail perdent de l'argent sur CFD à levier (ESMA/AMF) ; ce skill réduit les erreurs de risque, il ne rend pas le trading rentable.
