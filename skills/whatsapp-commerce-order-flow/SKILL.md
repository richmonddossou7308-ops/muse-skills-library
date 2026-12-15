---
name: whatsapp-commerce-order-flow
description: >
  Use when a small Benin business takes orders through WhatsApp: wa.me click-to-chat links with prefilled structured order messages, catalog links, cart-to-message formatting, fallback when WhatsApp is absent, anti-spam boundaries. Not for WhatsApp Business API automation or bulk messaging.
---

# Commerce par WhatsApp : de la fiche produit à la commande structurée

## Pourquoi ce canal marche au Bénin
Le client a déjà WhatsApp, paie sa data au Mo, et fait confiance à une
conversation plus qu'à un formulaire. Le but n'est pas de remplacer la
boutique, mais de transformer une visite en message de commande complet,
sans compte ni mot de passe.

## Le lien click-to-chat
Format : `https://wa.me/<numero_international>?text=<message_encode>`.
- Numéro au format international sans `+` ni espaces (Bénin : 229 suivi du
  numéro, en tenant compte des formats récents à vérifier avec le client).
- Message pré-rempli encodé en URL ; l'utilisateur peut le relire et le
  modifier avant envoi : c'est une feature de confiance, pas un bug.
- Bouton visible sur chaque fiche produit et dans le panier, libellé clair :
  « Commander sur WhatsApp », pas une icône seule.

## Message de commande structuré
Composer un message que le vendeur peut traiter sans aller-retour :
```text
Bonjour, je commande :
- Pain viennois au chocolat x2 — 1 000 FCFA
- Croissant x4 — 2 000 FCFA
Total : 3 000 FCFA
Nom : ...
Quartier / livraison : ...
Paiement : Mobile Money / à la livraison
```
- Prix recalculés au moment de la composition, jamais repris d'un texte figé.
- Référence courte de commande incluse si le site en génère une, pour
  rapprocher message, paiement Mobile Money et livraison.
- Longueur raisonnable : un message de 40 lignes sera tronqué ou ignoré.

## Catalogue et fiches
- Lien profond vers le produit du catalogue WhatsApp Business quand il existe,
  sinon vers la fiche du site avec photo ; le client doit voir ce qu'il commande.
- Photos légères (voir low-bandwidth-data-budget-design) : une image de
  3 Mo ne se chargera pas sur une connexion comptée.
- Prix et disponibilité à jour : un catalogue périmé détruit la confiance
  plus vite qu'une absence de catalogue.

## Confirmation et suivi côté vendeur
1. Répondre avec confirmation : total, frais de livraison, délai, moyen de
   paiement ; ne pas laisser le client dans le vide après son message.
2. Envoyer le lien de paiement Mobile Money ou les instructions exactes
   (numéro, montant, référence à indiquer) ; vérifier le paiement avant
   préparation, pas sur capture d'écran seule.
3. Messages de statut sobres : confirmée, en préparation, en livraison, livrée.
4. Horaires d'ouverture affichés ; hors horaires, message d'absence poli avec
   délai de réponse réaliste.

## Limites et règles à respecter
- Pas d'envoi en masse non sollicité : WhatsApp sanctionne le spam par la
  restriction puis le bannissement du numéro ; la liste de diffusion exige
  que le destinataire ait enregistré le numéro.
- L'API WhatsApp Business (modèles de messages, coûts par conversation,
  prestataire) est un autre chantier : ne la promettre que si le volume le
  justifie et que le budget par conversation est accepté.
- Repli si WhatsApp absent : numéro de téléphone cliquable et formulaire
  simple ; ne jamais bloquer la commande sur un seul canal.
- Données personnelles : ne demander dans le message que le nécessaire à la
  livraison ; ne pas faire circuler de codes secrets de paiement.

## Critères de validation
- Lien testé sur Android et iPhone, message pré-rempli correct et encodé.
- Commande multi-produits lisible d'un coup d'œil par le vendeur.
- Numéro vérifié par un envoi réel avant publication du bouton.
- Parcours complet simulé : commande, confirmation, paiement, livraison.
