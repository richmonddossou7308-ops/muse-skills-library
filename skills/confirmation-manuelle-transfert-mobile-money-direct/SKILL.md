---
name: confirmation-manuelle-transfert-mobile-money-direct
description: "Encaisser par transfert Mobile Money direct sur le numéro de la boutique, sans agrégateur : instructions claires, référence de commande, vérification dans l'historique. Utiliser quand le client paie directement sur MTN MoMo, Moov Money ou Celtiis Cash. Ne pas utiliser pour un checkout hébergé SASPay (voir boutique-saspay-checkout-benin)."
---

# Confirmation manuelle d'un transfert Mobile Money direct

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- La boutique reçoit les paiements sur son numéro marchand ou personnel dédié.
- Les clients envoient des montants sans motif et les rapprochements échouent.
- Il faut décider quand la commande part après un transfert direct.

Ne pas utiliser pour :
- Checkout hébergé et webhook : boutique-saspay-checkout-benin.
- Détection de faux justificatifs : fraude-faux-justificatif-paiement-mobile-money.

## Principes

- Un transfert direct n'a ni webhook ni statut automatique : la discipline du registre remplace l'automatisation.
- Le numéro de réception officiel est unique, publié partout à l'identique, avec le nom du titulaire annoncé pour que le client vérifie avant d'envoyer.
- La commande ne part qu'après écriture retrouvée dans l'historique du compte, jamais sur la seule parole du client.

## Procédure

1. Publier les instructions : opérateur, numéro, nom du titulaire, montant exact, motif à inscrire égal au numéro de commande quand l'opérateur le permet.
2. Demander au client d'envoyer la référence de transaction après transfert, pas seulement une capture.
3. Retrouver l'écriture dans l'historique : montant, expéditeur, heure, référence ; cocher la commande payée dans le registre.
4. En cas de montant inférieur, annoncer le complément exact ; en cas de trop-perçu, proposer remboursement ou avoir, au choix du client.
5. Séparer l'argent de la boutique de l'argent personnel : numéro dédié dès que possible, relevé quotidien rapproché des commandes.
6. Ne jamais communiquer de code PIN, ni demander celui du client, ni valider une demande de retrait reçue par SMS.

## Exemple chiffré (FCFA)

Commande K-214 de 13 500 FCFA : instructions envoyées avec numéro officiel et titulaire, client transfère avec motif K-214, écriture retrouvée dans l'historique, commande marquée payée et préparée. Sans écriture retrouvée, la préparation attend et le client est informé.

## Messages modèles

- « Payez 13 500 FCFA sur notre numéro officiel, titulaire affiché au nom de la boutique, motif K-214. Envoyez ensuite la référence de transaction ; nous préparons dès vérification dans notre compte. »
- « Nous ne retrouvons pas encore votre transfert dans notre historique. Vérifiez le numéro destinataire sur votre reçu et envoyez-nous la référence exacte. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Changer de numéro de réception selon le client ou le jour.
- Préparer et expédier sur capture, puis découvrir l'absence d'écriture.
- Mélanger encaissements boutique et dépenses personnelles sans registre.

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

- Les frais de transfert et leurs règles de partage entre client et boutique varient par opérateur : à vérifier et à annoncer avant paiement, jamais découverts après.
- Un numéro personnel dédié n'offre pas les garanties d'un compte marchand : limites et conditions à vérifier auprès de l'opérateur.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
