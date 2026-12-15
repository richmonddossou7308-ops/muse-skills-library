---
name: commande-whatsapp-message-structure
description: "Transformer un panier en message WhatsApp de commande complet et sans ambiguïté : produits, quantités, prix, total, lieu. Use when: « le message WhatsApp de commande est incomplet », bouton commander, format de commande [boulangerie]/ClientPlus. Not for: construire toute la boutique (boutique-whatsapp-fcfa-benin), paiement en ligne SASPay (boutique-saspay-checkout-benin), catalogue natif WhatsApp (catalogue-whatsapp-business-limites)."
---
# Checkout WhatsApp : message de commande structuré et complet

## Objectif
- Le commerçant doit pouvoir préparer la commande sans poser une seule question de clarification.
- Le client relit un récapitulatif exact avant envoi : aucun prix ne change entre le site et WhatsApp.

## Contenu obligatoire du message
- En-tête : « Bonjour [boutique], je commande : »
- Une ligne par produit : quantité x nom + variante — prix unitaire — sous-total.
- Sous-total produits, frais de livraison (ou « à confirmer selon le quartier » si non calculable), total général en FCFA.
- Nom du client, quartier/ville de livraison, point de repère, numéro à appeler si différent.
- Mode de paiement choisi : à la livraison ou Mobile Money (sans jamais demander de code secret).
- Horaire souhaité si le métier l'exige (fête, repas), sinon rien d'inutile.

## Format type (à adapter aux vrais prix)
- Bonjour [boulangerie], je commande :
- 2 x Cocktail [nom] 33 cl — [prix] F = [sous-total] F
- 1 x Pack [nom] — [prix] F
- Sous-total : [X] F / Livraison Calavi : [Y] F / Total : [Z] F
- Nom : … / Quartier : … / Repère : … / Paiement : à la livraison

## Règles techniques
- Message pré-rempli via lien wa.me encodé correctement : accents et retours à la ligne testés sur Android réel.
- Le panier reste modifiable avant envoi ; après envoi, toute modification se fait en conversation, confirmée par écrit.
- Si le total dépasse un seuil fixé par le commerçant, proposer l'acompte Mobile Money selon sa règle réelle, annoncée avant.
- Ne jamais inclure dans le message de donnée sensible (code Mobile Money, mot de passe).

## Côté commerçant : réponse type
- Accuser réception avec relecture du total et du délai réel : « Bien reçu, total [Z] F, livraison vers [heure réelle]. Je confirme ? »
- Attendre le « oui » du client avant préparation pour les produits périssables ou sur mesure.
- Enregistrer la commande (date, client, total, statut) dans le suivi, même simple tableur.

## Critères de succès
- Zéro commande à clarifier sur produit, quantité, prix ou lieu sur un échantillon de 20 commandes.
- Le total du message égale toujours le total du panier affiché, testé après chaque changement de prix.

## Limites honnêtes
- WhatsApp n'est pas un système de paiement ni de stock : la confirmation humaine reste nécessaire.
- Sans réponse rapide du commerçant, le meilleur message ne convertit pas : prévoir horaires et message d'absence honnête.

## Quand utiliser / quand ne pas utiliser
- Utiliser dès que la demande touche directement le périmètre décrit dans la description de cette skill.
- Utiliser aussi en relecture d'un existant : appliquer la checklist point par point et noter les écarts.
- Ne pas utiliser pour un sujet voisin déjà couvert par une skill dédiée : suivre le renvoi « Not for » de la description.
- Ne pas utiliser pour inventer prix, stock, avis, délais ou résultats : ces données viennent du commerçant.
- En cas de doute entre deux skills, choisir celle dont le déclencheur correspond au livrable demandé, pas au contexte général.

## Erreurs fréquentes à éviter
- Copier une boutique étrangère (carte bancaire, livraison 24 h partout) sans adapter au paiement et à la logistique du Bénin.
- Afficher un prix attractif puis ajouter des frais découverts au dernier moment : la confiance et la commande tombent ensemble.
- Optimiser le design avant de vérifier prix, stock, photos réelles et délai de réponse WhatsApp.
- Lancer un changement sans mesure avant : impossible ensuite de savoir s'il a aidé ou nui.
- Promettre au commerçant un résultat chiffré (ventes, première place Google) qu'aucune skill ne peut garantir.
- Oublier le téléphone bas de gamme : tester aussi sur petit écran, réseau faible et forte luminosité.

## Procédure de mise en œuvre
- 1. Recueillir les faits réels : produits, prix FCFA, stock, zones et frais de livraison, horaires, paiement accepté.
- 2. Photographier ou vérifier les photos réelles ; écarter toute image qui ne montre pas le produit vendu.
- 3. Appliquer la méthode de cette skill sur un premier périmètre limité (une catégorie, un produit phare).
- 4. Tester le parcours complet comme un client : trouver, choisir, commander, recevoir la confirmation.
- 5. Mesurer avant/après sur une période comparable et décider de généraliser, ajuster ou revenir en arrière.
- 6. Noter ce qui a été changé et quand, pour ne pas refaire ni défaire sans raison.

## Vérification finale avant livraison
- Tous les prix affichés correspondent au tarif réel du commerçant, vérifiés un par un.
- Aucun avis, stock, délai, prix barré ou résultat n'est inventé ou exagéré.
- Le parcours fonctionne sur 320, 360 et 390 px sans débordement ni texte coupé.
- Le bouton WhatsApp ouvre une conversation avec le bon numéro et un message compréhensible.
- Les informations de livraison et de paiement sont identiques sur tous les canaux (site, catalogue, réseaux).
- Le commerçant sait quoi mettre à jour lui-même et à quelle fréquence.
