---
name: free-hosting-vercel-cloudflare-netlify-limits
description: "Use when: choosing free hosting for a real site and explaining quotas, commercial-use rules and what happens when limits are hit. Not for: promising unlimited free production or migrating a paid server blindly."
---

# Hébergement gratuit : Vercel vs Cloudflare Pages vs Netlify vs GitHub Pages

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: choosing free hosting for a real site and explaining quotas, commercial-use rules and what happens when limits are hit. Not for: promising unlimited free production or migrating a paid server blindly.

## Architecture

- Vercel Hobby : excellent Next.js, mais personnel/non commercial, quotas mensuels durs.
- Cloudflare Pages : statique généreux, bande passante non plafonnée annoncée, builds limités, Functions quotas séparés.
- Netlify Free : crédits mensuels partagés entre déplois, bande passante et requêtes.
- GitHub Pages : statique personnel/projet, pas de commerce en ligne, limites douces.

## Étapes concrètes

1. Classer le site : statique, dynamique, commercial ou non, trafic estimé, besoins cron/websockets.
2. Chiffrer : déplois/mois, Go de transfert, invocations de fonctions, taille des fichiers.
3. Lire les conditions d'usage commercial à la date du choix et les citer au client.
4. Prévoir la sortie : domaine chez un registrar indépendant, export des données, plan payant chiffré.
5. Surveiller les quotas chaque mois avant le blocage, alerte à 70 %.

## Pièges

- Vendre un site e-commerce sur Vercel Hobby ou GitHub Pages : violation des conditions.
- Croire Netlify '100 Go gratuits' alors que les crédits couvrent ~15 Go si tout part en bande passante.
- Fichier vidéo >25 Mio sur Cloudflare Pages gratuit : refusé.
- Aucun plan de sortie : client otage du quota gratuit.

## Critères testables

- Tableau comparatif daté remis au client avec le choix justifié.
- Estimation de quota mensuelle écrite et marge de sécurité.
- Procédure de migration testée ou au moins documentée pas à pas.

## Prérequis, prix et limites du gratuit

- Vercel Hobby 0 $ non commercial, 100 Go, 1M invocations, 100 déplois/jour ; dépassement = attente ~30 jours (déc. 2026).
- Cloudflare Pages Free : 500 builds/mois, 1 à la fois, 20 000 fichiers, 25 Mio/fichier, statique illimité annoncé.
- Netlify Free : 300 crédits/mois, déploiement prod 15 crédits, bande passante 20 crédits/Go ; dépassement = sites en pause.
- GitHub Pages : site ≤1 Go, ~100 Go/mois en limite douce, pas d'activité commerciale.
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

## Mise à jour 13 décembre 2026 : verdict commercial et options ajoutées

- **Vercel Hobby = personnel/non commercial** (conditions Vercel,
  désactivation possible sans préavis). Un site qui vend ou encaisse
  (boutique, inscriptions payantes) n'y est pas conforme : migrer
  vers Cloudflare Pages ou Netlify Free, ou payer Vercel Pro.
  Procédure : skill migration-vercel-cloudflare-netlify-zero-downtime.
- **Cloudflare Pages Free** : aucune interdiction commerciale trouvée
  dans les pages officielles relues ; statique illimité annoncé,
  500 builds/mois, 20 000 fichiers, 25 Mio/fichier, Functions
  100 000 requêtes/jour partagées avec Workers. Meilleur gratuit
  immédiat pour un site commercial à trafic statique/vidéos.
- **Netlify Free** : commercial permis, mais 300 crédits/mois durs
  (déploiement prod 15, bande passante 20/Go) ; dépassement = pause.
- **Surge** (skill surge-hebergement-statique-gratuit) : statique
  seulement, projets/domaines illimités, domaine + certificat
  gratuits, bande passante non mesurée, 450 Mo/projet ; redirections
  et mot de passe en Pro 30 $/mois.
- **Deno Deploy** (skill deno-deploy) : pertinent seulement pour une
  app Deno ; pas une cible de migration pour un site Next.js existant.
- **GitHub Pages** : pas d'activité commerciale en ligne, écarté
  pour une boutique.
