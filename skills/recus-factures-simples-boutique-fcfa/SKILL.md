---
name: recus-factures-simples-boutique-fcfa
description: "Émettre des reçus et factures simples et traçables pour une boutique béninoise : numérotation, mentions utiles, copie conservée. Utiliser quand un client demande une preuve d'achat ou qu'un paiement à la livraison doit être tracé. Ne pas utiliser pour la facturation comptable complète (voir invoice-generator)."
---

# Reçus et factures simples pour boutique en FCFA

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- Le client paie à la livraison et veut une preuve.
- Les ventes WhatsApp ne laissent aucune trace réconciliable.
- Un client professionnel demande une facture.

Ne pas utiliser pour :
- Factures formelles multi-devises et taxes : invoice-generator.
- Comptabilité et clôture : pos-caisse-stock-boutique.

## Principes

- Un reçu prouve un paiement ; une facture détaille une vente due ou payée. Ne pas confondre les deux documents.
- La numérotation est continue et sans trou inexpliqué : c'est elle qui rend le registre crédible.
- Le document remis au client et la copie conservée disent exactement la même chose.

## Procédure

1. Numéroter chaque document dans une série unique par type, sans réutiliser un numéro annulé : annuler par mention, pas par suppression.
2. Inscrire : identité de la boutique, date, numéro de commande lié, lignes produits et quantités, livraison, total en FCFA, mode de paiement, reste éventuel.
3. Pour un paiement Mobile Money, ajouter la référence de transaction vérifiée ; pour des espèces, la mention espèces et la personne qui a encaissé.
4. Remettre le document au client en papier ou en image lisible sur WhatsApp, et conserver la copie dans le registre du jour.
5. En fin de journée, rapprocher reçus émis, encaissements et commandes livrées ; tout écart est expliqué le soir même.
6. Ne jamais antidater ni réécrire un document : corriger par un nouveau document qui référence l'ancien.

## Exemple chiffré (FCFA)

Reçu n° R-1032 lié à la commande K-214 : produits 12 000 FCFA, livraison 1 500 FCFA, total 13 500 FCFA, payé par Mobile Money, référence vérifiée inscrite, reste 0 FCFA. Copie au registre, image envoyée au client.

## Messages modèles

- « Voici votre reçu R-1032 pour la commande K-214 : total 13 500 FCFA, payé par Mobile Money, reste 0 FCFA. »
- « Pour votre facture, donnez-moi le nom exact à inscrire ; nous l'émettons avec le détail de la commande et son numéro. »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Des reçus non numérotés impossibles à rapprocher des encaissements.
- Un total différent entre le message WhatsApp, le reçu et le registre.
- Inscrire des mentions fiscales inventées pour « faire officiel ».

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

- Les obligations béninoises de facturation normalisée et leurs mentions exactes ne sont pas vérifiées dans cette skill : se renseigner auprès de l'administration fiscale ou d'un comptable avant d'émettre des factures formelles.
- Aucun taux de taxe n'est affirmé ici : ne jamais en inventer sur un document client.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
