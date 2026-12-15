---
name: payment-flow-security-saspay-flutterwave
description: "Use when: sécuriser un parcours de paiement FCFA via SASPay ou Flutterwave dans une app générée ou Next.js : montant serveur, webhooks signés, idempotence, reçus. Not for: l'ouverture de compte marchand ni la négociation des frais ; Stripe et Paystack ne desservent pas le Bénin en direct."
---

# Sécurité des paiements SASPay et Flutterwave

Au Bénin, les voies réalistes sont SASPay et Flutterwave, en FCFA, par Mobile Money et carte selon les options activées. Les builders génèrent des paiements de démonstration qui acceptent le montant du navigateur et croient la page de retour. Cette skill impose le modèle sûr.

## 1. Principes non négociables

- Le montant, la devise (XOF) et les frais sont calculés et figés côté serveur avant redirection vers le prestataire.
- La confirmation vient du webhook signé ou d'une vérification serveur auprès du prestataire, jamais du seul retour navigateur.
- Chaque tentative a une référence unique ; un callback rejoué ne crée ni double commande ni double crédit.
- Les clés secrètes vivent en variables d'environnement serveur (voir ai-builder-secrets-vault-hygiene).

## 2. Parcours complet

- Panier → récapitulatif avec total et frais affichés → session de paiement créée côté serveur → paiement chez le prestataire → webhook → commande confirmée → reçu téléchargeable.
- Abandon, échec, expiration : états explicites, reprise possible sans double débit.
- Remboursement et annulation : rôles autorisés seulement, trace complète.
- Mode test d'abord, montants réels ensuite, avec une vraie petite transaction de bout en bout.

## 3. Contrôles d'attaque

- Modifier le montant dans le navigateur : le serveur doit l'ignorer ou rejeter.
- Rejouer un webhook valide : aucun effet double.
- Forger un retour « succès » sans paiement : commande non confirmée.
- Payer la commande d'un autre compte : refus ou rattachement impossible.

## 4. Traçabilité

- Journal : référence, montant, frais, statut, horodatages, identifiant prestataire.
- Rapprochement régulier entre commandes et relevés du prestataire.
- Reçu client : montant, frais, référence, moyen de paiement, sans données sensibles.

## Porte de sortie (checklist)

- [ ] Montant figé côté serveur
- [ ] Webhook signé ou vérification serveur
- [ ] Idempotence prouvée
- [ ] Transaction test réelle réussie

## Pièges à éviter

- Croire la page de retour navigateur.
- Montant accepté depuis le client.
- Clé secrète dans le front-end.

## Contexte maison

- Utilisateur : [nom] [nom] (Bénin) ; apps clients et concours, Next.js, Neon/Supabase, SASPay/Flutterwave en FCFA.
- Règles : fluide premium, zéro débordement de texte, retour possible partout, mobile-first, aucun filigrane promis sans vérification.
- Honnêteté : prix, quotas et limites vérifiés sur la source officielle et datés ; aucun paiement, compte ou clé créé sans accord explicite ; jamais plusieurs comptes gratuits.

## Procédure pas à pas

1. Définir le périmètre exact avant de commencer : quelle app, quel environnement, quelles données, quel niveau d'accès.
2. Rassembler les preuves existantes : export du code, captures, journaux, rapports précédents datés.
3. Appliquer les contrôles de cette skill dans l'ordre, du plus risqué au plus cosmétique.
4. Noter chaque constat avec son emplacement précis (écran, fichier, table ou parcours) et sa gravité.
5. Corriger ou faire corriger, puis rejouer le contrôle qui a échoué, pas seulement relire la promesse.
6. Clore par un verdict écrit : conforme, conforme avec réserves datées, ou bloqué avec raisons.

## Rapport de livraison attendu

- Périmètre et date du contrôle, version du code ou de l'app examinée.
- Constats classés bloquant / majeur / mineur, chacun avec preuve observable.
- Corrections appliquées et résultat du re-contrôle pour chaque constat.
- Réserves restantes assumées, avec échéance et responsable.
- Décision finale explicite : déployer, déployer avec réserves, ou ne pas déployer.

## Quand escalader à l'utilisateur

- Un constat touche l'argent réel, les données personnelles ou les accès admin.
- La correction exige un paiement, un nouveau compte, une clé ou un changement de plan.
- Le builder impose une limite (quota, modèle, déploiement) qui empêche de finir proprement.
- Deux options valables s'opposent (coût contre qualité, vitesse contre sécurité) : présenter les deux chiffrées.
- Le doute subsiste sur la propriété du code, un filigrane ou une clause des CGU avant usage commercial.
