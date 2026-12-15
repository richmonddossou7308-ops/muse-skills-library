---
name: nextjs-neon-saspay-vercel-production-benin
description: "Use when: shipping a real Benin product on Next.js App Router with Neon Postgres, SASPay checkout and Vercel hosting, like a bakery shop or a paid registration site. Not for: generic Next.js tutorials, Stripe-first shops, or static sites with no database and no payment."
---

# Next.js + Neon + SASPay + Vercel en production (Bénin)

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: shipping a real Benin product on Next.js App Router with Neon Postgres, SASPay checkout and Vercel hosting, like a bakery shop or a paid registration site. Not for: generic Next.js tutorials, Stripe-first shops, or static sites with no database and no payment.

## Architecture

- App Router: pages serveur par défaut, îlots client uniquement pour panier, formulaires et état interactif.
- Neon Postgres via driver HTTP serverless ou pooler selon le runtime ; une seule source de vérité pour commandes/inscriptions.
- SASPay côté serveur uniquement : création de session, relecture de session, webhook signé si configuré.
- Vercel : variables d'environnement séparées preview/production, domaine, logs, rollback par déploiement précédent.
- Admin caché : route non listée, auth serveur, aucune donnée client exposée dans le bundle public.

## Étapes concrètes

1. Modéliser d'abord les tables (produits, commandes, paiements, utilisateurs) avec contraintes et index avant l'UI.
2. Écrire les lectures en Server Components, les mutations en Server Actions ou Route Handlers validées par schéma (zod).
3. Créer la commande en base AVANT la session SASPay, avec référence unique et montant recalculé serveur.
4. Après retour du payeur, relire la session SASPay côté serveur ; ne jamais marquer payé depuis l'URL de retour seule.
5. Déployer en preview, tester sur téléphone réel (360 px), puis promouvoir ; vérifier fluidité du scroll et zéro débordement horizontal.
6. Mesurer : temps de réponse des pages clés, erreurs 5xx dans les logs, sessions de paiement orphelines.

## Pièges

- Clé SASPay ou URL Neon dans un composant client : fuite immédiate, tout secret reste serveur.
- Prix envoyé par le navigateur accepté tel quel : recalculer depuis le catalogue en base.
- Vercel Hobby est personnel/non commercial : un site qui vend ou encaisse doit passer Pro ou changer d'hébergeur.
- Neon gratuit s'endort après 5 min d'inactivité : première requête plus lente, prévoir timeouts et retry lecture.
- Images produit lourdes non compressées : LCP catastrophique sur 4G béninoise.

## Critères testables

- Commande test complète : création, session SASPay, paiement sandbox ou petit montant réel validé, statut relu en base.
- Aucun secret dans le HTML/JS livré (grep du build).
- 360×740 et 1280 px : aucun texte qui déborde, aucun scroll horizontal, boutons tactiles ≥44 px.
- Rollback testé : redéployer la version précédente en moins de 5 minutes.

## Prérequis, prix et limites du gratuit

- Vercel Hobby 0 $ : 100 Go transfert/mois, 1M invocations, usage personnel non commercial uniquement ; Pro ~20 $/siège/mois.
- Neon Free 0 $ : 1 Go/projet, 100 CU-heures/projet/mois, 5 Go egress, scale-to-zero 5 min (vérifié déc. 2026).
- SASPay : pas d'abonnement annoncé, commission par transaction selon contrat ; vérifier le tarif exact dans le dashboard avant de promettre un prix.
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
