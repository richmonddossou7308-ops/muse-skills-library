---
name: design-system-brand-kit-tokens-css-variables
description: "Use when: turning a client's logo, colours and type into reusable design tokens and components so every page/poster stays consistent and mobile-first. Not for: inventing a brand identity from scratch or logo design contests."
---

# Design system et Brand Kit : tokens CSS réutilisables

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: turning a client's logo, colours and type into reusable design tokens and components so every page/poster stays consistent and mobile-first. Not for: inventing a brand identity from scratch or logo design contests.

## Architecture

- Tokens : couleurs (primaire, accent, fond, texte, états), espacements, rayons, ombres, typographie.
- Variables CSS ou thème Tailwind comme source unique, jamais de hex dispersés.
- Composants : bouton, carte, champ, badge prix, en-tête, pied — états hover/focus/disabled.
- Brand Kit livrable : logo versions, palette, polices, exemples d'usage et interdits.

## Étapes concrètes

1. Extraire les vraies couleurs du logo/fichiers client, vérifier contrastes AA.
2. Définir échelle typographique mobile-first, titres qui ne débordent jamais (clamp, retour à la ligne).
3. Construire la page de composants et la tester à 360 px et 1280 px.
4. Appliquer aux pages réelles, supprimer les styles ad hoc au fur et à mesure.
5. Documenter en une page : quand utiliser quoi, exemples copiables.

## Pièges

- Glassmorphism partout illisible sur fond photo chargé.
- Texte qui déborde de sa carte sur petit écran : tester les mots longs en français.
- Deux rouges 'presque pareils' selon les pages : dérive de marque.
- Police décorative pour les prix et formulaires.

## Critères testables

- Grep : aucune couleur hex hors fichier de tokens (sauf exceptions listées).
- Composants vérifiés 360/768/1280 px, zéro débordement, focus visible.
- Client capable de reconnaître sa marque sur site, affiche et réseaux.

## Prérequis, prix et limites du gratuit

- CSS variables/Tailwind gratuits ; polices Google Fonts gratuites avec licences à respecter.
- Figma gratuit limité (projets/éditeurs) ; le livrable doit aussi exister en code, pas que dans Figma.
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
