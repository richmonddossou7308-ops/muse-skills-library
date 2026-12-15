---
name: biela-dev-app-builder
description: "Use when: building or prototyping a website, web/mobile app, store, CRM, SaaS dashboard or game with Biela.dev (biela.dev) from a plain-language prompt, importing a GitHub repo/branch into its cloud workspace, or deciding if its free/paid token plans fit a project. Not for: local/offline installation, CLI/API/MCP automation, or production migration without code export and security review — Biela is a proprietary hosted SaaS with no official local install found."
---

# Biela.dev — AI App Builder (SaaS hébergé, pas d'outil local)

Vérifié le 12 déc. 2026 sur le site officiel uniquement : https://biela.dev/ ,
https://biela.dev/pricing , https://biela.dev/terms , https://biela.dev/privacy ,
https://biela.dev/compare/lovable-vs-bolt et les guides officiels
https://biela.dev/guides/ai-app-builder-prompt-examples .
Éditeur déclaré : TITAN LABS SOFTWARE DEVELOPMENT L.L.C (Dubai, UAE,
Trade License No. 927733) ; distributeur/facturation : TeachMeAI Institute
(ex-TeachMeCode Institute LLC, Trade License No. 1119554, Dubai).
Ne pas confondre avec biel.ai, bela.im ou bialet.dev (produits différents).

## Ce que c'est

Builder d'apps IA type Lovable/Bolt : on décrit en langage naturel un site,
une web app, une app mobile, un jeu, une boutique, un CRM, un SaaS ou une
app de réservation ; un orchestrateur coordonne des agents spécialisés
(Coding, Design, Mobile, Game, Research, Testing, Git) qui planifient,
écrivent le code, testent et (en payant) déploient, dans un workspace cloud
persistant propre à chaque compte (machine + disque, vrais dev servers et
bases de données). Stacks annoncées : JavaScript, plus PHP et Python avec
preview live (Laravel, Django, FastAPI, Flask) ; mobile iOS/Android avec
agent dédié, 12 cadres téléphone/tablette et test Expo Go par QR code ;
jeux avec agent Game dédié. Intégrations annoncées : Supabase (base + auth),
Stripe (paiements), GitHub (import d'un repo ET d'une branche comme projet,
page GitHub avec carte des branches, save/push/pull/merge/rebase).
Brand Kit inclus dans tous les plans. Prompt Library (154 prompts) et
galerie de templates sur la page d'accueil. Modèles : Claude Sonnet et
Haiku en gratuit ; Claude Opus ajouté en payant.

## Prix réels et limites (page pricing officielle, 12 déc. 2026, USD)

| Plan | Mensuel | Annuel (-10 %) | Tokens | Workspace gratuit | Projets / déploys Vercel | Images/vidéo IA | Marques / stockage |
|---|---|---|---|---|---|---|---|
| Free | 0 $ | 0 $ | 1M, une seule fois, jamais rechargé | 1 h, une fois | 3 projets, AUCUN déploiement | consomment des tokens | 1 marque / 1 GB |
| LaunchPad | 29 $/mois | 313 $/an | 10M/mois | 3 h/mois | 10 projets / 5 déploys | 20 images / 1 vidéo par mois | 10 marques / 3 GB |
| Creator Plus | 59 $/mois | 637 $/an | 25M/mois | 5 h/mois | 30 projets / 15 déploys | 50 images / 1 vidéo par mois | 50 marques / 10 GB |
| Builder Pro | 199 $/mois | 2 149 $/an | 90M/mois | 10 h/mois | 100 projets / 50 déploys | 140 images / 1 vidéo par mois | 200 marques / 50 GB |

- Compte obligatoire (nom/e-mail/mot de passe ou fournisseur d'auth tiers) ;
  carte non requise pour le Free. Un seul compte Free par utilisateur :
  créer plusieurs comptes pour regagner des tokens gratuits = violation
  matérielle des CGU (résiliation de tous les comptes liés). Ne jamais le faire.
- Le Free est un essai unique, pas un palier durable : 1M tokens une fois,
  1 h de workspace, pas de déploiement web, packs de tokens impossibles.
  Les anciens articles « 200K tokens/jour gratuits » sont périmés.
- Tokens : chaque plan/build/test/correction en consomme ; après le temps
  de workspace gratuit, le temps de fonctionnement consomme environ
  54K tokens/heure (machine standard). Tokens de plan non utilisés :
  aucun report. Packs (plan payant actif requis, valables 30 jours) :
  10M = 39 $, 40M = 140 $, 150M = 450 $.
- Déploiements : payants uniquement ; si l'abonnement s'arrête, les sites
  déployés tournent encore 30 jours puis sont arrêtés (restaurés à la
  reprise d'abonnement). Domaine personnalisé et adresse onbiela.dev en payant.
- Renouvellement automatique au prix alors en vigueur ; annulation effective
  en fin de période, sans remboursement de la période en cours (droits
  EU/UK de rétractation 14 jours selon CGU §13-14 ; hors EU/UK, frais
  annoncés non remboursables une fois le service commencé). Taxes en sus.
- Coûts tiers NON couverts par les tokens : domaine, hébergement externe,
  base hors Biela, APIs IA appelées par l'app déployée, e-mail/SMS,
  prestataires de paiement — comptes ouverts au nom de l'utilisateur,
  payés directement au fournisseur.
- Propriété : les CGU disent que le « Generated Output » (code, sites,
  images, vidéos produits) appartient à l'utilisateur, sous réserve du
  §8.2 (à relire avant usage commercial). Licence du service lui-même :
  limitée, non exclusive, non transférable, révocable ; pas d'open source.
- Filigrane/badge : aucune mention de watermark ou de badge imposé trouvée
  dans les CGU ni sur la page pricing au 12 déc. 2026 — ce n'est pas une
  garantie : vérifier visuellement la preview et tout déploiement avant
  de promettre « sans filigrane » à un client.

## Installation locale / CLI / API / MCP : rien d'officiel trouvé

Aucune CLI, API publique, serveur MCP, paquet npm/pip, binaire ou dépôt
GitHub officiel d'installation n'a été trouvé sur le site officiel ni dans
sa documentation au 12 déc. 2026. C'est un SaaS navigateur + workspace
cloud : rien à installer sous ~/workspace/tools/, rien d'utilisable hors
ligne ou sans compte. Ne jamais télécharger un prétendu « installateur
Biela » depuis un site tiers (risque phishing) ; seul domaine officiel
vérifié : biela.dev (et ses sous-domaines, ex. adresses onbiela.dev des
projets déployés). La voie de sortie du code est GitHub (sync/push vers un
repo de l'utilisateur) : la confirmer dans l'interface AVANT de payer.

## Méthode de prompt (guides officiels Biela)

Un bon premier prompt nomme six choses ; chaque blanc laissé est deviné
par l'IA. Gabarit officiel adapté :

```text
Build a [type d'app] for [qui]. Goal: [une phrase].
Users: [rôles, qui voit/fait quoi]. Screens: [3 à 6 écrans, lequel s'ouvre d'abord].
Data: [entités et champs principaux, requis/uniques].
Rules: [statuts, limites, annulations, qui peut changer quoi].
Style: [ton, couleurs, clair/sombre, mobile-first ou desktop-first].
Leave out for now: [fonctions pour un message ultérieur].
Ask me before guessing anything unclear.
```

- Pour les apps, Biela montre une carte d'architecture (écrans, routes,
  où vivent les données) à valider avant génération : la relire vraiment.
- Itérer : une modification par message ; les suivis peuvent être mis en
  file pendant que les agents travaillent. Relire la première version
  contre le prompt et lister ce qui manque ou est faux avant de corriger.
- Secrets : les clés Supabase vont dans le vault du projet, jamais dans le
  chat. Vérifier quelles tables sont lisibles par n'importe qui (RLS).
- Avant tout usage réel : relire le code généré, tester les parcours
  critiques (inscription, paiement, permissions par rôle), vérifier les
  en-têtes/SEO/perf, pousser sur GitHub, cloner et builder en local
  (npm install / npm run build) pour prouver que le code vit hors Biela.
  Les CGU elles-mêmes avertissent : sorties IA possiblement inexactes,
  bugs et failles de sécurité ; validation = responsabilité de l'utilisateur.

## Usage concret pour cet utilisateur

- Utile comme banc d'essai rapide d'une variante de site (ex. maquette
  boutique [boulangerie], page concours, CRM simple, jeu promo) ou pour
  importer un repo GitHub existant et prototyper une fonction — à condition
  de préparer le prompt complet AVANT d'ouvrir le compte, car le Free
  (1M tokens, 1 h, aucun déploiement) ne se recharge jamais.
- Ne remplace pas la production actuelle (Next.js + Neon + SASPay sur
  Vercel pour [boulangerie] et le concours) : migrer exigerait un plan payant
  (dès 29 $/mois), la preuve d'export GitHub propre, et le rebranchement
  des paiements Mobile Money (Stripe n'accepte pas le Bénin en direct ;
  garder SASPay/Flutterwave). Aucun paiement ni compte sans accord explicite.
- Vidéo/contenu : quota d'1 vidéo IA par mois même en payant et images
  limitées (20 à 140/mois) — inadapté aux pubs vidéo ; garder les outils
  vidéo existants. Valeur réelle ici = prototype web/mobile rapide, pas
  production vidéo.
