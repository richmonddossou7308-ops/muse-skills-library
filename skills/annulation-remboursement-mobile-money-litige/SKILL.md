---
name: annulation-remboursement-mobile-money-litige
description: "Traiter une annulation ou un remboursement Mobile Money en FCFA : qui décide, quel canal, quel délai annoncé, quelle preuve. Utiliser quand un client annule après paiement ou conteste un débit. Ne pas utiliser pour la politique de retours produits (voir retours-echanges-boutique-fcfa-operationnel)."
---

# Annulation, remboursement Mobile Money et litiges de paiement

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- Le client a payé puis annule avant préparation ou avant départ.
- Un double débit ou un montant erroné est signalé.
- Le client menace d'une contestation auprès de son opérateur.

Ne pas utiliser pour :
- Retour physique d'un produit livré : retours-echanges-boutique-fcfa-operationnel.
- Remboursement technique via API agrégateur : saspay-checkout-integration.

## Principes

- Le remboursement suit le canal d'origine quand c'est possible : même numéro Mobile Money que le payeur, pour éviter les détournements vers un tiers.
- Un délai de remboursement annoncé est un engagement : annoncer la fourchette réelle observée, pas l'instantané espéré.
- Les frais déjà engagés (livraison partie, produit préparé périssable) se traitent selon la règle annoncée avant paiement, pas inventée au litige.

## Procédure

1. Identifier la commande, le paiement vérifié, son montant et son canal avant toute promesse.
2. Classer le cas : annulation avant préparation, après préparation, après départ, erreur de montant, double paiement.
3. Appliquer la règle annoncée à la commande ; si aucune règle n'existait, trancher en faveur du client pour cette fois et écrire la règle ensuite.
4. Rembourser vers le numéro payeur d'origine, avec le numéro de commande en motif quand le canal le permet.
5. Envoyer la preuve d'émission du remboursement et annoncer le délai d'apparition selon l'opérateur, à vérifier.
6. Journaliser : commande, montant, motif, canal, référence de remboursement, date ; ce registre sert en cas de contestation ultérieure.
7. En cas de contestation opérateur ou agrégateur, répondre avec les preuves : commande, paiement vérifié, livraison ou remboursement émis, dans le délai demandé.

## Exemple chiffré (FCFA)

Double paiement de 12 000 FCFA vérifié dans l'historique : remboursement de 12 000 FCFA vers le numéro payeur le jour même, référence communiquée au client, délai d'apparition annoncé prudemment selon l'opérateur, dossier journalisé.

## Messages modèles

- « Nous avons bien reçu deux paiements de 12 000 FCFA pour la commande K-214. Nous vous remboursons 12 000 FCFA sur le même numéro aujourd'hui et nous vous envoyons la référence. »
- « Annulation reçue avant préparation : remboursement intégral de 18 000 FCFA sur votre numéro Mobile Money. Voici la référence d'émission. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Rembourser vers un autre numéro fourni dans l'urgence sans vérification.
- Promettre « remboursement immédiat » alors que l'opérateur prend plus de temps.
- Retenir des frais jamais annoncés avant le paiement.

## Critères de succès

- Le client connaît le prix total, le délai et la règle applicable avant de payer ou de se déplacer.
- Chaque décision est traçable : numéro de commande, montant en FCFA, fait daté, personne responsable.
- Les cas limites suivent la règle annoncée à l'avance, sans improvisation au cas par cas.
- Les motifs d'incident sont journalisés et revus chaque semaine pour corriger la cause.

## Registre minimal et revue hebdomadaire

Tenir un registre unique, papier ou tableur, relu chaque semaine par la personne responsable :

- Date et heure de chaque fait important, en heure locale de la boutique.
- Numéro de commande concerné, jamais seulement le prénom du client.
- Montant en FCFA entiers : total, payé, reste, remboursement éventuel.
- Canal utilisé : espèces, MTN MoMo, Moov Money, Celtiis Cash ou agrégateur.
- Référence de transaction vérifiée quand un paiement électronique est en jeu.
- Décision prise et règle annoncée au client qui la justifie.
- Nom de la personne qui a traité le dossier, pour savoir qui relancer.
- Suite attendue et date limite : rappel, remboursement, retrait, réassort.
- Motif d'incident classé en quelques catégories stables, sans texte libre interminable.
- Action corrective décidée quand le même motif revient trois fois dans le mois.

La revue hebdomadaire compare ce registre aux encaissements et aux commandes livrées.
Tout écart inexpliqué est traité avant la semaine suivante, pas accumulé.
Les chiffres revus servent à ajuster les règles affichées aux clients, jamais à les contourner en silence.

## Limites et points à vérifier

- Il n'existe pas, à connaissance vérifiée ici, de mécanisme de chargeback Mobile Money identique à celui des cartes : les voies de contestation passent par l'opérateur ou l'agrégateur, conditions à vérifier au cas par cas.
- Les délais et frais de remboursement par opérateur ne sont pas affirmés dans cette skill : à vérifier.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
