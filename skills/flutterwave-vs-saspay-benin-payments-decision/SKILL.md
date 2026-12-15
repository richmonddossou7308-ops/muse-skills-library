---
name: flutterwave-vs-saspay-benin-payments-decision
description: "Use when: choosing a payment provider for a Benin-based seller (Mobile Money XOF, cards, diaspora) and stating honestly what Stripe/Paystack/Flutterwave cannot do locally. Not for: implementing a specific provider already chosen, or tax/legal advice."
---

# Paiements au Bénin : SASPay, Flutterwave, Stripe, Paystack

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: choosing a payment provider for a Benin-based seller (Mobile Money XOF, cards, diaspora) and stating honestly what Stripe/Paystack/Flutterwave cannot do locally. Not for: implementing a specific provider already chosen, or tax/legal advice.

## Architecture

- Critères : pays du marchand, moyens des clients (MTN MoMo, Moov, Celtiis), devise XOF, reversement, frais totaux, support.
- Stripe : pas d'ouverture directe pour une entreprise béninoise ; voie société étrangère = coûts et obligations, pas un contournement gratuit.
- Paystack : pays marchands limités (Nigeria, Ghana, Kenya, Afrique du Sud…) ; pas d'inscription béninoise directe.
- Flutterwave : couverture Mobile Money variable par pays, vérifier l'entité et le corridor Bénin avant de promettre.
- SASPay et agrégateurs locaux/régionaux : souvent le chemin réel pour XOF Mobile Money.

## Étapes concrètes

1. Lister qui paie, d'où, avec quoi (mobile money local, carte diaspora, virement).
2. Vérifier sur les pages officielles pays supportés, à la date du projet, et noter la date.
3. Calculer le coût complet par vente de 5 000 et 50 000 XOF, frais payeur inclus.
4. Tester un vrai petit paiement et un reversement avant de vendre au client la solution.
5. Prévoir le plan B : lien de paiement manuel, paiement à la livraison, WhatsApp confirmé.

## Pièges

- Copier un tutoriel Stripe pour un marchand béninois : blocage au KYC.
- Annoncer 'carte acceptée' sans corridor de reversement prouvé.
- Oublier les frais côté payeur dans le prix affiché : abandon au checkout.
- Créer des comptes au nom d'autrui ou de fausses entités : interdit, risque de gel des fonds.

## Critères testables

- Tableau de décision daté avec sources officielles par fournisseur.
- Paiement test + reversement reçus et montants rapprochés.
- Prix final affiché au client = total débité, vérifié sur capture.

## Prérequis, prix et limites du gratuit

- Aucun encaissement gratuit : commissions typiques de l'ordre de 1,5 à 4 % selon canal/fournisseur, à confirmer contractuellement.
- Merchant-of-record (Paddle, Lemon Squeezy…) : possible pour produits numériques internationaux, commissions plus élevées, pas du Mobile Money local.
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
