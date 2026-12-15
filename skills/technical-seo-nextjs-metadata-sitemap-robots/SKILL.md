---
name: technical-seo-nextjs-metadata-sitemap-robots
description: "Use when: making a Next.js site crawlable and shareable (metadata, Open Graph, sitemap, robots, canonical, JSON-LD) for a local business or catalogue. Not for: content marketing strategy, link buying, or guaranteed ranking promises."
---

# SEO technique Next.js : métadonnées, sitemap, robots, données structurées

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: making a Next.js site crawlable and shareable (metadata, Open Graph, sitemap, robots, canonical, JSON-LD) for a local business or catalogue. Not for: content marketing strategy, link buying, or guaranteed ranking promises.

## Architecture

- Metadata par page : title unique, description, canonical, Open Graph/Twitter avec image 1200×630.
- sitemap.xml généré depuis les données réelles (produits, pages), robots.txt cohérent.
- JSON-LD LocalBusiness/Product avec uniquement des faits vérifiés (prix, horaires, zone).
- URLs propres en français sans accents, redirections 301 lors de renommages.

## Étapes concrètes

1. Auditer : pages indexables, doublons, 404, titres manquants (crawl local type Screaming Frog gratuit limité ou script maison).
2. Générer sitemap/robots par le framework, exclure admin, panier, paramètres de tri.
3. Ajouter données structurées et les valider avec l'outil officiel de test des résultats enrichis.
4. Vérifier partage WhatsApp/Facebook : image, titre et description réels via débogueur.
5. Soumettre dans Search Console, suivre couverture et requêtes, corriger les erreurs.

## Pièges

- Promettre la première place Google : impossible à garantir, surtout gratuitement.
- JSON-LD avec faux avis/prix : risque de pénalité et perte de confiance.
- Bloquer CSS/JS dans robots.txt : rendu Google dégradé.
- Pages produits sans texte réel, que des images : invisibles en recherche.

## Critères testables

- Sitemap valide, 100 % des URLs en 200 et canonical correct.
- Test résultats enrichis sans erreur critique.
- Aperçu de partage vérifié sur WhatsApp et Facebook.

## Prérequis, prix et limites du gratuit

- Search Console et outils de test gratuits ; le SEO technique ne remplace ni contenu ni réputation.
- Annuaires locaux gratuits existent, fiches payantes optionnelles ; ne jamais payer sans accord du client.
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
