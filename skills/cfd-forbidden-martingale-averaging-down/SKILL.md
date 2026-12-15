---
name: cfd-forbidden-martingale-averaging-down
description: "Détecte et refuse les schémas interdits en CFD : martingale, doublement après perte, renforcement d'une position perdante, moyenne à la baisse en levier. Use when a plan involves increasing size after losses, averaging down, doubling down, or recovering losses with bigger trades."
---

# Interdictions CFD : martingale et renforcement perdant

Cadre durable de l'utilisateur : compte Capital.com réel, prudence d'abord, audit en lecture seule avant toute discussion d'action, aucune exécution autonome. Ce skill sert à calculer, contrôler et présenter ; il ne passe jamais d'ordre et ne promet jamais de profit.

## Schémas interdits, sans exception

- Martingale : augmenter la taille après une perte pour « récupérer » en un trade gagnant.

- Renforcement perdant / moyenne à la baisse : ajouter à une position en perte pour améliorer le prix moyen.

- Élargir le stop, retirer le stop, ou déposer des fonds pour éviter une clôture : même famille, même refus.

- Série de trades de plus en plus gros le même jour après des pertes, même déguisée en « setups différents ».

## Pourquoi ça ruine, en chiffres

- Doubler à chaque perte : après 5 pertes, la taille vaut 32 fois la première ; avec un risque initial de 0,5 %, le sixième trade risque environ 16 % du capital pour récupérer 1,5 %.

- La probabilité d'une série perdante longue n'est pas négligeable sur des centaines de trades ; le schéma gagne souvent petit et perd une fois tout.

- Le levier et l'appel de marge ferment les positions avant le « retournement » espéré : la moyenne à la baisse consomme la marge qui devait protéger le compte.

## Alternatives autorisées

- Accepter le stop, noter la perte dans le journal, attendre un nouveau plan indépendant au risque normal de 0,5 % maximum, dans les limites jour/semaine.

- Si l'idée reste valable après invalidation, elle doit redevenir un plan complet revalidé, pas un ajout à l'ancienne position.

## Conduite de l'agent

- Nommer le schéma détecté, montrer l'arithmétique, refuser de calculer une taille de récupération.

- Proposer la pause et la revue post-trade ; si l'utilisateur insiste, rappeler la règle durable qu'il a lui-même fixée et demander une confirmation écrite de changement de cadre, hors séance et à froid.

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
