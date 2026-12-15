---
name: web-performance-mobile-benin-low-bandwidth
description: "Use when: making a site fast on Benin mobile networks (4G variable, téléphones modestes) by hitting LCP/INP/CLS budgets with measured before/after. Not for: desktop-only dashboards or video-streaming optimisation."
---

# Performance web mobile et faible bande passante (Core Web Vitals)

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: making a site fast on Benin mobile networks (4G variable, téléphones modestes) by hitting LCP/INP/CLS budgets with measured before/after. Not for: desktop-only dashboards or video-streaming optimisation.

## Architecture

- Budgets : LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1 sur mobile milieu de gamme, page ≤1 Mo hors vidéo.
- Images : WebP/AVIF, tailles responsives, dimensions explicites, lazy-load sous le pli.
- JS : moins de code client, découpage par route, pas de librairie d'animation lourde pour un fondu.
- Cache CDN, compression, polices limitées (2 graisses max, display swap).

## Étapes concrètes

1. Mesurer avant : Lighthouse mobile + test réel sur téléphone, noter LCP/INP/CLS et poids.
2. Traiter le LCP : image héros optimisée/prioritaire, texte serveur, pas de carrousel bloquant.
3. Éliminer CLS : réserver les espaces images/bannières, pas d'injection tardive au-dessus du contenu.
4. Réduire INP : handlers courts, pas de gros re-renders, listes virtualisées si longues.
5. Remesurer après, publier les chiffres au client, budget vérifié en CI si possible.

## Pièges

- Vidéo autoplay lourde en héros sur mobile : données du client brûlées.
- Animations partout qui saccadent : fluidité perçue pire que sans animation.
- Tester uniquement sur fibre bureau : faux sentiment de vitesse.
- Images 4000 px affichées en 360 px.

## Critères testables

- Lighthouse mobile performance ≥85 sur pages clés ou écarts expliqués.
- Scroll fluide sans saccade visible sur téléphone réel, zéro débordement.
- Poids de page mesuré et sous le budget convenu.

## Prérequis, prix et limites du gratuit

- Lighthouse/PageSpeed gratuits ; CDN gratuit selon hébergeur avec quotas.
- Optimisation d'images Vercel Hobby limitée (5 000 transformations/mois) : pré-compresser soi-même.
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
