---
name: surge-hebergement-statique-gratuit
description: "Use when: publishing a static site free with Surge (unlimited projects, free custom domain and certificate, no bandwidth metering) and explaining its publish-rate and size limits. Not for: server-side apps, functions, or sites needing redirects/password protection on the free plan."
---

# Surge : hébergement statique gratuit, domaine personnalisé inclus

Skill originale, vérifiée le 13 décembre 2026 sur surge.sh/pricing.
Surge publie un dossier de fichiers statiques en une commande ;
il ne construit rien et n'exécute aucun code serveur.

## Quand l'utiliser / quand éviter

Use when: site vitrine, landing page, documentation ou maquette
statique à mettre en ligne vite, avec domaine personnalisé gratuit
et sans compteur de bande passante. Éviter pour Next.js serveur,
API, base de données, formulaires traités côté serveur : choisir
Cloudflare Pages/Netlify (voir free-hosting-vercel-cloudflare-netlify-limits).

## Limites gratuites vérifiées (déc. 2026)

- 0 $, projets et domaines illimités, domaine personnalisé et
  certificat automatique gratuits sur tous les plans.
- Bande passante non mesurée, aucun dépassement facturé.
- Projet : 450 Mo et 10 100 fichiers maximum.
- Publication : 30 par domaine / 15 min, 200 par domaine / jour,
  500 par compte / jour ; dépasser met la publication en pause,
  le site en ligne continue de servir.
- Compte non vérifié par e-mail : rythme de publication réduit.
- Pro 30 $/mois : seulement mot de passe (AUTH) et redirections/
  réécritures (ROUTER) en plus. Ne pas le vendre comme nécessaire.

## Étapes concrètes

1. Construire le site en local, vérifier le dossier de sortie
   (index.html à la racine, poids total sous 450 Mo).
2. Installer le CLI (`npm install -g surge`), créer le compte
   seulement avec l'accord de l'utilisateur, vérifier l'e-mail.
3. Publier : `surge ./dist nom-du-projet.surge.sh` ; pour un
   domaine propre, publier directement sur le domaine et pointer
   le DNS (CNAME vers geo.surge.world ou nameservers Surge).
4. SPA : ajouter `200.html` (copie de index.html) pour le routage
   client ; page `404.html` personnalisée ; `--force https`.
5. Tester sur téléphone réel en réseau mobile, vérifier HTTPS,
   poids des pages et zéro débordement de texte à 360 px.
6. Noter les limites dans le dossier projet et le plan de sortie
   (les fichiers statiques se redéploient tels quels ailleurs).

## Pièges

- Attendre un build serveur ou des fonctions : Surge ne fait ni l'un ni l'autre.
- Redirections propres ou mot de passe en gratuit : c'est le Pro payant.
- Vidéos lourdes dans le projet : 450 Mo partent vite, héberger
  les médias ailleurs et les référencer.
- Publier en boucle depuis la CI sans tenir compte des quotas.

## Critères testables

- URL HTTPS répond, certificat valide, pages clés testées mobile.
- Poids et nombre de fichiers mesurés sous les limites.
- Procédure de republication et de retour arrière écrite
  (révisions conservées, rollback possible).

## Prérequis, prix et limites du gratuit

- Node/npm pour le CLI, compte e-mail vérifié, 0 $ sans carte.
- Aucun compte n'est créé par cette skill sans accord explicite.
- Mobile-first : 360 px d'abord, cibles tactiles ≥ 44 px.

## Livrable attendu

Site statique en ligne et mesuré, limites écrites, prochaine
étape payante éventuelle chiffrée — jamais présentée comme gratuite.

## Checklist de mise en production

- Dossier de sortie propre, secrets absents des fichiers publiés.
- HTTPS forcé, 404 et routage SPA testés.
- Quotas de publication notés, sauvegarde des sources hors Surge.
