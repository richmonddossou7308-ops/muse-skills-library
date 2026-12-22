---
name: choix-hebergement-backend-render-cloudrun-aws
description: "Use when: choosing where to host a backend, API, bot or worker for free or cheap between Render, Google Cloud Run and AWS, or explaining their free tiers, sleep/cold-start, database expiry and billing traps. Not for: static sites or shop frontends (Vercel/Netlify/Surge), or AWS cost optimisation of an existing bill."
---

# Choisir l'hébergement backend : Render, Cloud Run ou AWS

Skill originale, chiffres revérifiés le 17 décembre 2026 sur les
pages officielles de tarifs (Render, cloud.google.com/run/pricing,
aws.amazon.com/free). Les tarifs changent : revérifier avant tout
engagement, ne jamais citer ces chiffres de mémoire sans date.

## La question qui décide

1. Prototype/démo à montrer vite, réveil lent acceptable ?
2. Application réelle peu visitée qui doit rester gratuite longtemps ?
3. Projet financé par crédits, stockage de fichiers, IA hébergée,
   ou compétence cloud à vendre à des clients ?
4. Juste un site vitrine ou une boutique ? Alors aucun des trois :
   Vercel/Netlify (statique + fonctions) restent meilleurs.

## Render — le plus simple

- Connecter le dépôt GitHub, déploiement automatique, Postgres et
  Key Value au même endroit. Idéal prototype, démo client.
- Gratuit : service web 512 Mo, 750 heures d'instance/mois par
  workspace, mais **s'endort après 15 min sans trafic**, réveil
  environ 1 minute au premier clic. Inacceptable pour un webhook
  qui doit répondre tout de suite.
- **Postgres gratuit expire 30 jours après création** (1 Go, pas de
  sauvegarde, 14 jours de grâce puis suppression) : jamais pour des
  données clients.
- Payant : service toujours éveillé dès 7 $/mois, Postgres dès
  6 $/mois. Bande passante Hobby 5 Go/mois incluse.

## Google Cloud Run — gratuit durable, scale-to-zero

- Conteneurs : démarre à la requête, retombe à zéro sans trafic,
  facturation à la seconde d'usage réel.
- Gratuit chaque mois, sans date de fin, par compte de facturation
  (partagé entre projets) : en facturation à la requête,
  **2 millions de requêtes, 180 000 vCPU-secondes, 360 000
  GiB-secondes** (base us-central1 ; africa-south1 Johannesburg est
  aussi Tier 1). Une petite app peu visitée peut rester à 0 $.
- Démarrage à froid de quelques secondes, pas une minute.
- Pièges : il faut un compte de facturation Google Cloud, donc en
  pratique une carte, même à facture zéro ; la base de données est
  séparée (Cloud SQL ou autre) et c'est elle qui coûte ; builds et
  images de conteneur se facturent à part. Poser une alerte budget
  dès le premier jour.

## AWS — la boîte à outils complète

- Plus de 200 services assemblés soi-même : EC2 (serveur virtuel),
  Lightsail (serveur prix fixe simple), Lambda (fonctions
  scale-to-zero), S3 (fichiers), RDS (bases gérées), Amplify
  (hébergement web), Bedrock (modèles IA à l'usage).
- Nouveau gratuit (comptes créés depuis le 15 juil. 2025) :
  **100 $ de crédits à l'inscription + jusqu'à 100 $ d'activités
  guidées**. Plan gratuit : jamais facturé mais le compte se ferme
  après 6 mois ou crédits épuisés. Plan payant : mêmes crédits puis
  facturation normale. L'ancien essai 12 mois ne vaut plus pour les
  nouveaux comptes. Revérifier l'état d'App Runner avant de le
  proposer à un nouveau compte.
- Pour une startup, la vraie porte est un programme de crédits
  type AWS Activate, bien supérieur aux 200 $ grand public :
  préparer le dossier (nom légal, année, contact officiel, page
  publique) et s'arrêter avant tout engagement de paiement.
- Pièges : facturation en dizaines de lignes, un service oublié
  allumé facture en silence ; complexité IAM/réseau/régions.
  Budget + alertes obligatoires dès le premier jour, nettoyer
  après chaque expérience.

## Règles de décision

- Prototype rapide, démo : Render gratuit, en annonçant le réveil.
- Backend réel gratuit durable qui doit monter en charge :
  Cloud Run, si la carte de facturation est possible.
- Crédits startup, fichiers S3, IA Bedrock, compétence vendable :
  AWS, via le programme de crédits quand il existe.
- Ne jamais créer de compte, saisir de carte ou activer un plan
  payant sans l'accord explicite de l'utilisateur pour cette
  action précise. Secrets et clés uniquement dans les formulaires
  sécurisés, jamais en chat ni dans le code.

## Critères testables avant de conclure

- Chiffres cités avec leur date et revérifiés sur la page officielle.
- Coût mensuel estimé au trafic réel, base de données comprise.
- Temps de réveil/démarrage à froid mesuré, pas supposé.
- Alerte budget posée et plan de sortie noté (données exportables).
