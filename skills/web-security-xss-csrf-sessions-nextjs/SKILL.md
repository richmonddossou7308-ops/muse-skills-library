---
name: web-security-xss-csrf-sessions-nextjs
description: "Use when: hardening a Next.js/React app against XSS, CSRF, session theft and missing security headers before real users and payments. Not for: penetration testing third-party sites or offensive security."
---

# Sécurité web : XSS, CSRF, sessions et en-têtes (Next.js)

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: hardening a Next.js/React app against XSS, CSRF, session theft and missing security headers before real users and payments. Not for: penetration testing third-party sites or offensive security.

## Architecture

- Échappement par défaut React ; dangerouslySetInnerHTML uniquement avec sanitisation stricte (DOMPurify).
- Sessions : cookies HttpOnly, Secure, SameSite, durée courte + rotation après login.
- CSRF : SameSite + jetons pour formulaires sensibles, vérifier Origin sur mutations.
- En-têtes : CSP, X-Content-Type-Options, Referrer-Policy, frame-ancestors.
- Autorisation serveur sur chaque mutation : l'UI cachée n'est pas une protection.

## Étapes concrètes

1. Inventorier entrées utilisateurs et endroits d'affichage HTML riche.
2. Ajouter validation schéma serveur, limites de taille, rate limiting sur auth et paiement.
3. Configurer en-têtes et tester avec un scanner d'en-têtes gratuit.
4. Tester : script injecté dans un champ profil, requête cross-site forgée, session après logout.
5. Journaliser les événements de sécurité sans mots de passe ni jetons.

## Pièges

- JWT longue durée dans localStorage : vol par XSS.
- CSP copiée-collée qui casse le paiement ou, pire, unsafe-inline partout.
- Admin protégé seulement par URL secrète.
- Erreurs détaillées exposant requêtes SQL et chemins serveur.

## Critères testables

- Payloads XSS de test affichés en texte, jamais exécutés.
- Mutation sans jeton/origine valide refusée en test.
- En-têtes présents sur pages et API, vérifiés par requête réelle.

## Prérequis, prix et limites du gratuit

- Outils de scan d'en-têtes et OWASP ZAP gratuits en local.
- Audit de sécurité formel = prestation payante ; cette skill couvre l'hygiène, pas une certification.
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
