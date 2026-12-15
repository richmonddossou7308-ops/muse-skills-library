---
name: saspay-checkout-webhook-idempotency-benin
description: "Use when: integrating SASPay hosted checkout for XOF payments (MTN/Moov/Celtiis, card) with server-side verification and duplicate-proof order handling. Not for: Stripe/Paystack integrations or manual Mobile Money confirmation by screenshot."
---

# SASPay : checkout, webhook et idempotence (Bénin)

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: integrating SASPay hosted checkout for XOF payments (MTN/Moov/Celtiis, card) with server-side verification and duplicate-proof order handling. Not for: Stripe/Paystack integrations or manual Mobile Money confirmation by screenshot.

## Architecture

- Session de checkout créée côté serveur avec référence métier unique (commande/inscription).
- Montant en XOF recalculé serveur, jamais reçu du navigateur.
- Confirmation par relecture de session et/ou webhook signé ; l'URL de retour n'est qu'un affichage.
- Table paiements : référence, session, statut, montant, horodatages, payload brut conservé.

## Étapes concrètes

1. Créer la commande 'en attente' puis la session SASPay, stocker l'identifiant de session.
2. Rendre le traitement idempotent : même webhook reçu 3 fois = un seul effet (contrainte unique + transition d'état gardée).
3. Vérifier signature/secret du webhook si fourni, répondre vite, traiter en arrière-plan si lourd.
4. Réconcilier chaque jour : sessions payées sans commande confirmée et inversement.
5. Afficher des états honnêtes : en attente, confirmé, expiré, échoué — avec bouton réessayer.

## Pièges

- Marquer payé parce que le client revient sur /merci : fraude triviale.
- Double clic = double session = double débit possible : verrouiller par référence.
- Clé secrète SASPay dans le front ou dans un dépôt public.
- Confondre clé test et clé live, sandbox et production (401 trompeurs).

## Critères testables

- Webhook rejoué deux fois en test : un seul reçu, un seul statut final.
- Montant modifié côté client : rejeté ou ignoré, prouvé par test.
- Session expirée : parcours de reprise propre sans nouvelle commande en double.

## Prérequis, prix et limites du gratuit

- SASPay : commission par transaction selon contrat, pas de paiement 'gratuit' ; vérifier frais MTN/Moov/Celtiis/carte dans le dashboard avant tout prix affiché.
- Exemple réel : inscription 1 100 XOF + 39 XOF de frais affichés au payeur (déc. 2026) — toujours montrer le total avant paiement.
- Aucun compte, aucune clé et aucun abonnement ne sont créés par
  cette skill : toute inscription ou tout paiement exige l'accord
  explicite de l'utilisateur, avec le prix annoncé avant.
- Mobile-first quand il y a une interface : 360 px d'abord, fluidité
  du scroll, zéro débordement de texte, cibles tactiles ≥ 44 px,
  test sur téléphone réel avant de déclarer terminé.

## Livrable attendu

Un résultat vérifié et mesuré (chiffres, captures ou logs), les
limites restantes écrites noir sur blanc, et la prochaine étape
payante éventuelle chiffrée — jamais présentée comme gratuite.

## Checklist de mise en production

- Variables d'environnement de production distinctes de celles de test.
- Secrets absents du dépôt, des logs et du code livré au navigateur.
- Sauvegarde récente restaurée une fois, pas seulement créée.
- Parcours critique testé sur téléphone réel en réseau mobile.
- Erreurs surveillées : logs consultés après le premier déploiement.
- Quotas gratuits notés avec leur date de réinitialisation.
- Prix et frais affichés au client égaux aux montants réellement débités.
- Page de contact ou WhatsApp fonctionnelle en cas de blocage client.
- Retour arrière possible : version précédente ou procédure écrite.
- Limites restantes annoncées au client avant validation finale.
- Aucune donnée de test présentée comme une vraie donnée client.
- Documentation courte remise : accès, renouvellements, seuils payants.
