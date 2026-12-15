---
name: fastapi-flask-choosing-production-api
description: "Use when: choosing between FastAPI and Flask for a production API or small web service, then hardening validation, auth and deployment. Not for: full CMS/back-office needs (Django) or data-science notebooks."
---

# FastAPI ou Flask : choisir et durcir une API Python

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: choosing between FastAPI and Flask for a production API or small web service, then hardening validation, auth and deployment. Not for: full CMS/back-office needs (Django) or data-science notebooks.

## Architecture

- FastAPI : validation Pydantic, OpenAPI auto, async ; idéal API typée consommée par mobile/Next.js.
- Flask : minimal, synchrone, extensions à assembler ; idéal petit service ou webhook simple.
- SQLAlchemy + Alembic pour Postgres, migrations relues à la main.
- Auth : jetons courts + refresh, ou sessions cookie HttpOnly selon le client ; jamais les deux au hasard.

## Étapes concrètes

1. Écrire le contrat d'API (routes, schémas, codes d'erreur) avant le code.
2. Valider toutes les entrées par schéma, limiter tailles et pagination (curseur ou page bornée).
3. Ajouter healthcheck, logs structurés sans secrets, timeouts sur appels externes.
4. Tests httpx/TestClient sur succès, 401, 403, 422 et idempotence des POST sensibles.
5. Conteneuriser ou déployer avec un seul worker au début, mesurer avant de scaler.

## Pièges

- CORS ouvert à * avec credentials : faille classique.
- Clés API comparées en clair ou loggées.
- Async FastAPI avec appels bloquants dedans : tout le service rame.
- Flask dev server en production : interdit, utiliser gunicorn/waitress.

## Critères testables

- OpenAPI à jour et exemples testés automatiquement.
- Charge simple (k6/hey) : p95 mesuré et noté.
- Aucun secret dans les logs d'erreur provoqués volontairement.

## Prérequis, prix et limites du gratuit

- FastAPI/Flask gratuits open source ; coût = hébergement et base.
- Free tiers : sommeil et CPU partagé ; webhooks de paiement exigent un service éveillé ou un mécanisme de relecture.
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
