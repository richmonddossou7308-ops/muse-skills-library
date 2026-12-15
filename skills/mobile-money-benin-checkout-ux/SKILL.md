---
name: mobile-money-benin-checkout-ux
description: >
  Use when designing Mobile Money payment in Benin (MTN MoMo, Moov Money, Celtiis) via an aggregator: pending states, USSD push timeouts, polling vs webhook truth, XOF amounts without decimals, idempotency, reconciliation. Not for a specific provider API reference (use saspay-checkout-integration or flutterwave-integration).
---

# Paiement Mobile Money au Bénin : UX et états qui ne perdent pas d'argent

## Le parcours réel de l'utilisateur
L'utilisateur saisit son numéro, reçoit une demande de confirmation sur son
téléphone (push USSD / menu MoMo), compose son code secret, puis le réseau
confirme — ou pas, ou lentement. Entre « j'ai validé » et « le marchand est
payé », il y a un état d'attente que l'interface doit gérer honnêtement.

## États à modéliser explicitement
`initiated` -> `pending_user` (en attente de validation sur le téléphone) ->
`processing` -> `succeeded` | `failed` | `expired` | `unknown`.
- `unknown` est un vrai état : timeout réseau après validation possible.
  Ne jamais le transformer en échec ni relancer un second débit automatiquement.
- Chaque tentative a une référence unique marchande, visible par l'utilisateur
  et retrouvable au support.

## Règles d'interface
1. Avant l'envoi : récapitulatif montant total en FCFA, numéro débité,
   frais éventuels affichés avant validation, pas découverts après.
2. Pendant l'attente : écran d'attente clair (« Validez sur votre téléphone
   MTN/Moov, ne fermez pas cette page »), minuteur indicatif, pas de bouton
   « payer » réactivé qui créerait un double débit.
3. Après : succès seulement sur confirmation serveur ; échec avec raison
   compréhensible (solde insuffisant, refus, délai dépassé) et action suivante.
4. Reçu : référence, montant, date, moyen de paiement, téléchargeable ou
   envoyable par WhatsApp/e-mail ; l'utilisateur en aura besoin en cas de litige.

## Vérité côté serveur, jamais côté client
- La redirection de retour ou le callback navigateur ne prouve rien : vérifier
  par webhook signé de l'agrégateur et/ou relecture du statut via son API.
- Webhook idempotent : le même événement peut arriver deux fois ; traiter
  par référence, transitions d'état gardées (un `succeeded` ne redescend pas).
- Polling de statut borné (par exemple toutes les 5 s pendant 2 min) comme
  complément, pas comme seule source si un webhook existe.
- Réconciliation quotidienne : comparer transactions agrégateur et commandes ;
  les écarts `unknown` se résolvent par relecture, pas par supposition.

## Montants XOF
- Le franc CFA n'a pas de centimes en usage : montants entiers, formatés
  avec séparateur de milliers (15 000 FCFA), jamais 15000.00 à l'écran.
- Côté API, respecter le format exigé par l'agrégateur (chaîne décimale ou
  entier) et le tester en sandbox ; une erreur d'échelle x100 est classique.
- Arrondis et frais : calculer en entiers, afficher le total exact débité.

## Numéros et opérateurs
- Valider le format béninois, détecter l'opérateur par préfixe avec prudence
  (portabilité possible) et laisser l'utilisateur corriger l'opérateur choisi.
- Pré-remplir le numéro du compte sans l'imposer : on paie souvent avec un
  autre numéro que celui de contact.
- Ne jamais demander le code secret Mobile Money dans votre interface :
  il se compose uniquement dans le menu de l'opérateur. Le dire explicitement
  protège contre la fraude et rassure.

## Échecs et support
- Délai de validation dépassé : proposer de réessayer comme nouvelle tentative
  référencée, après vérification que la première n'a pas abouti.
- Page de statut retrouvable par référence, même après fermeture du navigateur.
- Journaliser références et statuts (jamais de code secret, jamais de données
  de carte) pour répondre au support sans demander de captures d'écran.

## Critères de validation
- Double clic, retour arrière, fermeture pendant l'attente : aucun double débit.
- Webhook rejoué : aucun double traitement de commande.
- Timeout simulé : état `unknown` résolu par relecture, utilisateur informé.
- Montants affichés entiers en FCFA, frais connus avant validation.
