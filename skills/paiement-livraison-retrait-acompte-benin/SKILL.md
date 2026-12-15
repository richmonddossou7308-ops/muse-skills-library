---
name: paiement-livraison-retrait-acompte-benin
description: "Concevoir le paiement à la livraison ou au retrait pour une boutique béninoise en FCFA : acompte Mobile Money, confirmation avant départ, refus et no-show. Utiliser quand un client demande « je paie à la livraison » ou quand les refus coûtent cher. Ne pas utiliser pour un checkout en ligne SASPay (voir boutique-saspay-checkout-benin) ni une réservation de service (voir booking-acompte-mobile-money)."
---

# Paiement à la livraison ou au retrait, avec acompte (Bénin)

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- Le client veut payer en espèces ou Mobile Money à la réception, à Calavi, Lokossa ou Cotonou.
- Les commandes refusées à la porte ou jamais retirées font perdre frais de coursier et stock bloqué.
- Il faut décider qui paie l'acompte, combien, et dans quel cas il est rendu.

Ne pas utiliser pour :
- Encaissement en ligne immédiat via agrégateur : boutique-saspay-checkout-benin.
- Réservation de salle ou prestation datée : booking-acompte-mobile-money.

## Principes

- Le paiement à la livraison transfère le risque au vendeur : produit immobilisé, coursier payé, refus possible. Il se réserve donc à des zones et montants maîtrisés.
- Un acompte n'est pas une punition : il couvre au minimum le coût irrécupérable d'un refus (livraison aller, produit périssable préparé), et son sort en cas d'annulation est annoncé avant paiement.
- Jamais de départ coursier sans confirmation fraîche : adresse, repère, numéro joignable et montant total restant dus, répétés par le client.
- Le solde se paie avant remise définitive quand le produit est facilement revendable ailleurs ; pour un produit ouvert ou consommable, le paiement précède l'ouverture.

## Procédure

1. Segmenter : client connu et historique propre = sans acompte possible ; nouveau client, grosse commande ou zone lointaine = acompte ; produit personnalisé ou périssable préparé = acompte renforcé ou prépaiement.
2. Fixer l'acompte en FCFA entiers, annoncé dans le récapitulatif : total, acompte payé, reste exact à la livraison, frais de livraison inclus ou non.
3. Recevoir l'acompte par le canal officiel de la boutique et le vérifier dans l'historique du compte, jamais sur capture d'écran seule.
4. Confirmer par écrit le créneau, le lieu et le reste à payer ; rappeler le matin ou avant départ selon le délai.
5. À l'arrivée, le coursier annonce le reste, encaisse, puis remet ; tout écart de montant se règle avec la boutique, pas en négociation improvisée à la porte.
6. En cas de refus ou d'absence : noter le motif, l'heure et le coût réel ; appliquer la règle d'acompte annoncée, sans inventer de pénalité après coup.
7. Après deux no-shows documentés, passer le client en prépaiement obligatoire et le lui dire poliment.

## Exemple chiffré (FCFA)

Commande de 18 000 FCFA livrée à Calavi : acompte de 3 000 FCFA vérifié sur le compte marchand, reste de 15 000 FCFA annoncé au client et au coursier. Si le client est absent après deux appels et l'attente convenue, l'acompte couvre le déplacement selon la règle annoncée avant paiement ; le produit non périssable retourne en stock après contrôle.

## Messages modèles

- « Votre total est de 18 000 FCFA, livraison comprise. Acompte de 3 000 FCFA maintenant pour réserver, reste de 15 000 FCFA à la livraison. Si vous annulez avant le départ du coursier, l'acompte vous est rendu. »
- « Le coursier part à 16 h. Confirmez svp : adresse, repère et numéro joignable. Reste à payer : 15 000 FCFA. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Envoyer un produit périssable ou personnalisé sans aucun engagement du client.
- Annoncer un acompte « non remboursable » sans dire dans quels cas, puis improviser.
- Laisser le coursier découvrir le montant restant à la porte.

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

- Les frais Mobile Money et les conditions de remboursement d'un acompte dépendent de l'opérateur et de l'agrégateur : à vérifier sur le compte réel, jamais annoncés de mémoire.
- Cette skill organise la pratique commerciale ; elle ne remplace pas un avis juridique sur les clauses d'annulation.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
