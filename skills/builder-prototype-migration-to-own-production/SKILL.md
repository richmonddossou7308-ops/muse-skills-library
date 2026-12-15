---
name: builder-prototype-migration-to-own-production
description: "Use when: migrating a prototype born inside an AI builder out to production we own: cleaning agent code, moving data/media, rewiring payments to SASPay FCFA, cutting the builder off. Not for: building a fresh Next.js/Neon/SASPay app from zero or keeping the builder as production host."
---

# Builder IA → production propre : Next.js, Neon, SASPay, Vercel

Le builder sert à prototyper vite ; la production d'un client béninois exige une pile que
  l'on maîtrise : Next.js déployé sur notre Vercel connecté, base Neon Postgres, paiements
  SASPay (ou Flutterwave) en FCFA — Stripe n'accepte pas le Bénin en direct, et le Stripe
  intégré au builder ne sert donc pas un vendeur local. Cette skill est le chemin de
  migration complet, déjà éprouvé sur le concours d'éloquence (Next.js + Neon + SASPay 1
  100 FCFA).

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Reprendre le code, pas le copier-coller

- Partir de l'export prouvé portable ; créer le repo de production propre, historique
  reparti ou conservé selon la propreté de l'existant.

- Nettoyer : composants morts générés par l'agent, dépendances inutilisées, textes de
  démonstration, données fictives.

- Passer Codacy en local (analyse gratuite installée) et corriger les alertes bloquantes
  avant le premier déploiement.

## Données et paiements

- Neon : projet production séparé du dev, migrations versionnées, sauvegardes, chaîne de
  connexion en variable d'environnement Vercel, jamais dans le code.

- SASPay : sessions de checkout côté serveur, montant en XOF entier, vérification du
  paiement côté serveur avant confirmation, reçu et statut commande en base.

- Prix affichés en FCFA formatés, frais éventuels annoncés avant paiement (ex. 1 100 + 39 =
  1 139 FCFA), aucun prix inventé.

- Flutterwave en alternative si le client l'exige ; jamais de promesse Stripe pour un compte
  béninois.

## Déployer et durcir

- Vercel : preview par branche, production promue depuis la preview validée, domaine client,
  variables par environnement.

- Fluidité premium : images optimisées et paresseuses, vidéos jamais toutes en lecture auto,
  zéro débordement mobile, retour partout, texte de formulaire lisible.

- Admin caché et protégé, commandes privées, aucun secret côté navigateur.

- Contrôle fumée réel : commande test payée de bout en bout en petit montant, puis
  remboursement/annulation selon le prestataire.

## Exemple concret

Exemple : prototype boutique né dans un builder, migré en Next.js + Neon + SASPay :
  catalogue réel en base, checkout 500 F pack [boulangerie] testé, site fluide sur téléphone
  d'entrée de gamme, domaine client, builder devenu inutile.

## Pièges à éviter

- Migrer le code sans migrer les données ni les médias.

- Brancher le paiement du builder (Stripe) pour un vendeur béninois qui ne pourra pas
  encaisser.

- Déployer en production sans commande test réelle de bout en bout.

## Critères d'acceptation

- [ ] Production sur Vercel/Neon/SASPay sous notre contrôle, builder débranché.

- [ ] Paiement FCFA prouvé par une transaction test complète.

- [ ] QA mobile fluidité/débordement/retour validée sur le domaine réel.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

