---
name: suivi-commande-notifications-whatsapp-consenties
description: "Informer le client de l'avancement de sa commande sur WhatsApp sans spam : statuts utiles, consentement, fréquence maîtrisée. Utiliser quand les clients demandent « ma commande est où ? » ou quand les relances agacent. Ne pas utiliser pour la diffusion marketing de masse ni l'API WhatsApp Business (voir whatsapp-automation)."
---

# Suivi de commande et notifications WhatsApp consenties

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- Les clients relancent faute d'information entre paiement et livraison.
- Il faut définir les statuts de commande et le message de chaque étape.
- Des messages promotionnels se mélangent aux messages de suivi.

Ne pas utiliser pour :
- Automatisation API et envois en volume : whatsapp-automation.
- Back-office logiciel des statuts : admin-backoffice-commandes-roles.

## Principes

- Une notification de suivi répond à une question du client avant qu'il la pose ; tout le reste est du marketing et exige un consentement distinct.
- Chaque statut envoyé correspond à un fait réel et daté : confirmée, en préparation, partie, livrée. Jamais d'avance fictive pour rassurer.
- Le client peut arrêter les messages non essentiels sans perdre les informations de sa commande en cours.

## Procédure

1. Définir 4 à 6 statuts maximum, dans les mots du client, chacun avec son déclencheur réel dans l'atelier ou chez le coursier.
2. À la confirmation, annoncer ce qui sera envoyé : « nous vous écrirons à la préparation et au départ du coursier ».
3. Envoyer un message par changement de statut, court, avec numéro de commande, fait nouveau et prochaine étape datée.
4. Regrouper les informations : pas trois messages en deux minutes pour un même événement.
5. Séparer strictement suivi et promotion : aucune offre commerciale glissée dans un message de livraison.
6. Respecter les horaires raisonnables ; un statut nocturne attend le matin sauf livraison en cours.
7. Journaliser les envois pour prouver ce qui a été dit en cas de litige, sans conserver les conversations plus que nécessaire.

## Exemple chiffré (FCFA)

Commande K-214 confirmée à 10 h 05, en préparation à 11 h, coursier parti à 15 h 40 avec arrivée estimée entre 16 h 30 et 17 h 30, livrée à 17 h 05. Quatre messages, chacun lié à un fait, aucun message promotionnel.

## Messages modèles

- « Commande K-214 confirmée : 13 500 FCFA, livraison comprise. Nous vous écrivons quand le coursier partira. »
- « K-214 : le coursier est parti. Arrivée estimée entre 16 h 30 et 17 h 30. Reste à payer : 0 FCFA, tout est réglé. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Envoyer « en route » alors que le colis est encore à la boutique.
- Ajouter une publicité à chaque statut jusqu'à provoquer un blocage.
- Relancer un client qui a demandé l'arrêt des messages.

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

- Les règles WhatsApp sur les messages marketing et les fenêtres de conversation évoluent : vérifier les conditions officielles Meta avant tout envoi automatisé ou en volume.
- Aucun envoi de masse sans consentement explicite et moyen de retrait simple.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
