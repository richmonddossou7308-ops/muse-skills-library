---
name: auth-session-security-generated-apps
description: "Use when: durcir inscription, connexion, sessions et réinitialisation dans une app générée : mots de passe, jetons, expiration, limitation des tentatives, comptes admin. Not for: la fédération d'identité d'entreprise (SAML/OIDC complexe) ni l'auth Supabase de base (voir nextjs-supabase-auth)."
---

# Authentification et sessions des apps générées

Les builders branchent une authentification qui fonctionne en démo : sessions éternelles, réinitialisation faible, admin par défaut. Cette skill passe chaque mécanisme au crible avant de vrais comptes.

## 1. Comptes et mots de passe

- Hachage moderne par le fournisseur d'auth ou la bibliothèque reconnue ; jamais de mot de passe en clair, jamais de hachage maison.
- Politique de mot de passe raisonnable, sans règles absurdes qui poussent à contourner.
- Aucun compte admin par défaut livré ; premier admin créé explicitement, mot de passe changé.
- Confirmation d'e-mail ou de téléphone avant les actions sensibles.

## 2. Sessions et jetons

- Expiration raisonnable, renouvellement propre, déconnexion qui invalide réellement côté serveur.
- Cookies de session protégés (HttpOnly, Secure, SameSite adapté) quand cookies il y a.
- Changement de mot de passe ou de rôle : anciennes sessions invalidées.
- Jetons de réinitialisation à usage unique, expirants, liés au compte.

## 3. Abus et limitation

- Limitation des tentatives de connexion et de réinitialisation, par compte et par origine.
- Messages d'erreur qui ne révèlent pas si un e-mail existe.
- Protection contre l'inscription automatisée proportionnée (captcha ou équivalent) sans bloquer les vrais utilisateurs mobiles.
- Journal des événements d'auth sensibles consultable par l'admin.

## 4. Tests

- Réutiliser un lien de réinitialisation : refusé. Session après déconnexion : refusée.
- Force brute simulée : ralentie ou bloquée. Compte suspendu : accès coupé partout.
- Parcours complets rejoués sur mobile : codes reçus, liens ouverts depuis la messagerie.

## Porte de sortie (checklist)

- [ ] Aucun admin par défaut
- [ ] Sessions expirantes et révocables
- [ ] Réinitialisation à usage unique
- [ ] Limitation des tentatives active

## Pièges à éviter

- Session éternelle « pour le confort ».
- Lien de réinitialisation réutilisable.
- Erreurs qui révèlent les e-mails existants.

## Contexte maison

- Utilisateur : [nom] [nom] (Bénin) ; apps clients et concours, Next.js, Neon/Supabase, SASPay/Flutterwave en FCFA.
- Règles : fluide premium, zéro débordement de texte, retour possible partout, mobile-first, aucun filigrane promis sans vérification.
- Honnêteté : prix, quotas et limites vérifiés sur la source officielle et datés ; aucun paiement, compte ou clé créé sans accord explicite ; jamais plusieurs comptes gratuits.

## Procédure pas à pas

1. Définir le périmètre exact avant de commencer : quelle app, quel environnement, quelles données, quel niveau d'accès.
2. Rassembler les preuves existantes : export du code, captures, journaux, rapports précédents datés.
3. Appliquer les contrôles de cette skill dans l'ordre, du plus risqué au plus cosmétique.
4. Noter chaque constat avec son emplacement précis (écran, fichier, table ou parcours) et sa gravité.
5. Corriger ou faire corriger, puis rejouer le contrôle qui a échoué, pas seulement relire la promesse.
6. Clore par un verdict écrit : conforme, conforme avec réserves datées, ou bloqué avec raisons.

## Rapport de livraison attendu

- Périmètre et date du contrôle, version du code ou de l'app examinée.
- Constats classés bloquant / majeur / mineur, chacun avec preuve observable.
- Corrections appliquées et résultat du re-contrôle pour chaque constat.
- Réserves restantes assumées, avec échéance et responsable.
- Décision finale explicite : déployer, déployer avec réserves, ou ne pas déployer.

## Quand escalader à l'utilisateur

- Un constat touche l'argent réel, les données personnelles ou les accès admin.
- La correction exige un paiement, un nouveau compte, une clé ou un changement de plan.
- Le builder impose une limite (quota, modèle, déploiement) qui empêche de finir proprement.
- Deux options valables s'opposent (coût contre qualité, vitesse contre sécurité) : présenter les deux chiffrées.
- Le doute subsiste sur la propriété du code, un filigrane ou une clause des CGU avant usage commercial.
