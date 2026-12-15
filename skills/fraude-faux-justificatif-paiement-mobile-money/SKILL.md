---
name: fraude-faux-justificatif-paiement-mobile-money
description: "Détecter les faux justificatifs et captures de paiement Mobile Money avant expédition : vérification sur le compte, référence, montant et expéditeur. Utiliser quand un client envoie une capture en pressant d'expédier. Ne pas utiliser pour la sécurité technique des webhooks (voir payment-flow-security-saspay-flutterwave)."
---

# Fraude et faux justificatifs de paiement Mobile Money

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- Un client envoie une capture de transfert et exige l'expédition immédiate.
- Le montant reçu ne correspond pas au total de la commande.
- Un même justificatif semble resservir pour plusieurs commandes.

Ne pas utiliser pour :
- Sécurité webhook et montant serveur : payment-flow-security-saspay-flutterwave.
- Réconciliation comptable complète : bank-and-mobile-money-reconciliation.

## Principes

- Une capture d'écran n'est pas une preuve de paiement : elle se fabrique en quelques minutes. La preuve est l'écriture dans l'historique du compte marchand ou la confirmation serveur de l'agrégateur.
- La pression temporelle est le signal d'alerte principal : plus l'expédition est exigée vite, plus la vérification doit être complète.
- Vérifier quatre éléments concordants : montant exact, numéro expéditeur, référence de transaction, heure cohérente avec la commande.

## Procédure

1. Ne jamais expédier sur capture seule ; ouvrir l'historique du compte ou le tableau de bord agrégateur et retrouver l'écriture.
2. Comparer montant reçu et total attendu, frais compris : un écart, même petit, bloque l'expédition jusqu'à explication.
3. Contrôler que la référence n'a pas déjà servi pour une autre commande ; tenir un registre des références utilisées.
4. Se méfier des SMS transférés et des numéros ressemblant à l'opérateur : seul l'historique du compte fait foi.
5. En cas de doute, proposer poliment une vérification conjointe : le client renvoie la référence, la boutique cherche, délai annoncé.
6. Documenter toute tentative : capture reçue, numéro, heure, décision ; signaler selon les canaux de l'opérateur si la fraude est avérée.
7. Former toute personne qui prépare les colis : aucun départ sans statut payé vérifié dans le registre.

## Exemple chiffré (FCFA)

Capture annoncée de 25 000 FCFA pour une commande de 25 000 FCFA, mais aucune écriture correspondante dans l'historique du compte marchand et référence déjà vue la veille. Expédition refusée poliment, vérification proposée, aucune accusation publique ; le client ne donne plus suite.

## Messages modèles

- « Merci pour la capture. Pour expédier, nous vérifions le paiement dans notre compte : il n'y apparaît pas encore. Pouvez-vous nous donner la référence de transaction affichée dans votre historique ? »
- « Le montant reçu est de 20 000 FCFA pour un total de 25 000 FCFA. Il reste 5 000 FCFA ; nous expédions dès réception du complément vérifié. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Expédier parce que la capture « a l'air vraie » et que le client presse.
- Accuser publiquement un client alors qu'un simple retard d'écriture est possible.
- Publier le numéro du fraudeur présumé sur les réseaux.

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

- Les délais d'apparition d'une écriture et les procédures de signalement varient par opérateur : à vérifier auprès de MTN, Moov ou Celtiis selon le cas.
- Ne jamais demander le code PIN ou un code reçu par SMS pour « vérifier » un paiement.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
