---
name: builder-vercel-preview-production-deploy
description: "Use when: deploying from an AI builder to Vercel, distinguishing preview and production deployments, deploy quotas and builder subdomains. Not for: generic Vercel CLI usage outside a builder or non-Vercel hosting."
---

# Builder IA — déploiement Vercel preview vs production

Chez Biela, le déploiement est payant dès LaunchPad 29 $/mois (5 déploys), Creator Plus 59
  $ (15), Builder Pro 199 $ (50) ; le Free n'a AUCUN déploiement. Domaine personnalisé et
  adresse type onbiela.dev sont en payant. Déployer depuis le builder est rapide mais
  opaque : cette skill rend le geste conscient — preview d'abord, production ensuite,
  quota suivi.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Preview d'abord, toujours

- Chaque état candidat part en déploiement preview (URL unique) et passe la QA multi-
  appareils avant toute promotion.

- Vérifier sur l'URL preview réelle : variables d'environnement de preview, appels API,
  paiement en mode test, absence de badge builder.

- Partager l'URL preview pour validation, pas l'URL de production en cours de chantier.

## Production = promotion, pas nouveau build

- Promouvoir le déploiement preview validé plutôt que redéployer un code différent : ce qui
  a été testé est ce qui part.

- Noter le commit exact déployé en production (hash + date + qui a validé).

- Après promotion : contrôle fumée sur le domaine réel (accueil, produit, panier, contact
  WhatsApp) en mobile.

## Quotas et sous-domaines

- Suivre le compteur de déploys du plan : 5/mois en LaunchPad partent vite si chaque micro-
  correction déploie ; regrouper.

- Le sous-domaine builder (type onbiela.dev) convient pour tester, pas comme adresse client
  définitive : pas de propriété, pas de SEO durable, dépendance à l'abonnement.

- Alternative maison : déployer le même code sur notre Vercel connecté (connecteur Muse) où
  l'on maîtrise projet, domaines et historique.

## Honnêteté prix

- Annoncer au client le coût réel : abonnement builder + domaine + éventuel hébergement, en
  FCFA convertis au taux du jour, sans promettre du gratuit durable.

## Exemple concret

Exemple : boutique déployée en preview depuis le builder, validée sur téléphone, promue en
  production sur le domaine client ; compteur : 3 déploys consommés sur 5, les prochaines
  corrections seront regroupées en un seul déploiement hebdomadaire.

## Pièges à éviter

- Déployer directement en production depuis le prompt sans preview.

- Brûler le quota de déploys en micro-corrections quotidiennes.

- Laisser le client communiquer sur le sous-domaine builder comme adresse officielle.

## Critères d'acceptation

- [ ] Preview validée avant promotion ; commit de production noté.

- [ ] Contrôle fumée mobile sur le domaine réel fait.

- [ ] Quota de déploys suivi ; coût annoncé en FCFA.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

