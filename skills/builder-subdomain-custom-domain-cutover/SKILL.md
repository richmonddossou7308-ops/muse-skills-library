---
name: builder-subdomain-custom-domain-cutover
description: "Use when: moving a site from a builder subdomain (onbiela.dev type) to the client's own domain with DNS, SSL and redirect checks. Not for: buying domains at the cheapest registrar or email DNS administration."
---

# Builder IA — du sous-domaine builder au domaine propre

Un site sur sous-domaine builder appartient, en pratique, au builder : si l'abonnement
  s'arrête, l'adresse meurt avec lui. Le passage au domaine propre du client est le moment
  où le site devient un actif. Il se prépare : DNS, SSL, redirections, et communication de
  la nouvelle adresse.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Préparer

- Domaine enregistré au nom du client (pas au nom de l'agence ni du builder), accès
  registrar documenté.

- Inventorier les URL partagées de l'ancien sous-domaine (réseaux sociaux, QR codes
  imprimés, cartes de visite).

- Vérifier que le plan builder ou l'hébergement cible autorise le domaine personnalisé
  (payant chez Biela).

## Basculer

- Ajouter le domaine dans Vercel/l'hébergeur, poser les enregistrements DNS demandés
  (A/CNAME), attendre la propagation sans multiplier les changements.

- SSL automatique vérifié en https sur www et sans www, un seul canonique, l'autre redirige
  en 301.

- Rediriger l'ancien sous-domaine vers le nouveau domaine si le builder le permet ; sinon,
  page d'annonce temporaire.

- Mettre à jour : liens WhatsApp/Facebook/Instagram, Google Business, sitemap, URLs de
  callback paiement et auth.

## Vérifier

- Navigation complète sur le nouveau domaine en mobile, formulaires et paiement test inclus.

- Anciennes URL importantes testées une à une (pas seulement l'accueil).

- Surveiller 48 h : erreurs 404, certificat, indexation.

## Exemple concret

Exemple : site pâtisserie d'abord sur sous-domaine builder pour valider, puis bascule sur
  le domaine du client avant l'impression des flyers Noël : QR code pointant sur le
  domaine propre, jamais sur le sous-domaine.

## Pièges à éviter

- Imprimer des QR codes vers le sous-domaine builder.

- Enregistrer le domaine au nom du prestataire : le client ne possède rien.

- Basculer le DNS un vendredi soir sans fenêtre de surveillance.

## Critères d'acceptation

- [ ] Domaine au nom du client, SSL valide, canonique unique.

- [ ] Anciennes URL redirigées ou annoncées ; liens sociaux à jour.

- [ ] Contrôle mobile complet sur le nouveau domaine.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

