---
name: revue-securite-ia-avant-deploiement
description: "Use when: orchestrer une revue de sécurité assistée par IA (commande type /security-review ou GitHub Action) avant déploiement d'un site ou d'une app de l'utilisateur, en couvrant ses angles morts par des contrôles déterministes et manuels. Not for: pentest, scan de tiers, ni audit complet d'un existant sans autorisation écrite."
---

# Revue de sécurité IA avant déploiement

Une revue par modèle de langage est un **complément**, jamais une preuve
d'absence de faille. Cette skill orchestre trois couches indépendantes et
interdit de déployer sur la seule foi d'un rapport « aucune faille ».

## Périmètre et autorisation

- Uniquement les systèmes de l'utilisateur ou couverts par une autorisation
  écrite nommant cible, fenêtre et méthodes. Jamais de scan, d'exploitation
  ou de test d'abus contre un tiers, un compte d'autrui ou un prestataire.
- Avant de commencer, écrire le périmètre : dépôt et branche ou diff,
  environnements (local, préproduction, production en lecture seule),
  surfaces (routes publiques, admin, webhooks, uploads, jobs, CI),
  données en jeu (commandes, paiements, comptes, fichiers générés).
- Aucun secret réel dans le prompt, le rapport, un log ou un artefact CI :
  seulement fichier:ligne, type et gravité. Un secret exposé est compromis :
  rotation d'abord, nettoyage ensuite.

## Couche 1 — Revue IA du diff

- Lancer la revue sur le **diff** (changements en attente ou pull request),
  pas sur tout le dépôt à chaque fois : contexte plus net, coût borné.
- Demander explicitement, par famille : secrets en dur ou journalisés,
  injection SQL/NoSQL/commande/XSS/XXE, authentification et autorisation
  (IDOR, élévation de rôle, session), cryptographie et aléatoire faibles,
  validation d'entrées, configuration (en-têtes, CORS, défauts), dépendances
  et chaîne d'approvisionnement, désérialisation et exécution de code,
  logique métier argent (montant accepté du navigateur, webhook non signé,
  rejeu non idempotent).
- Chaque finding exige un chemin concret : acteur, entrée, frontière
  franchie, impact, correction minimale. Sans scénario, c'est une question,
  pas un finding. Ne jamais « corriger tout d'un coup » sans relire chaque
  correctif : un correctif peut déplacer le contrôle côté client.
- Instructions personnalisées du projet : règles métier qui réduisent les
  faux positifs (ex. clé publique par conception protégée par RLS, leurres
  anti-copie inertes dans le build) sans jamais y écrire de vraie valeur.

## Couche 2 — Angles morts connus des revues IA

Les filtres anti-faux-positifs des revues automatisées excluent souvent,
par conception : déni de service, limitation de débit, épuisement mémoire
ou CPU, redirections ouvertes, validation générique sans impact prouvé.
Ces sujets se vérifient donc **à la main, à chaque déploiement** :

- Limites de débit et coût : connexion, réinitialisation par code,
  envoi d'e-mails/SMS, génération IA, recherche, export. Un endpoint
  coûteux sans limite est une facture ou un blocage en attente.
- Redirections et SSRF : toute URL fournie par l'utilisateur est validée
  contre une liste d'hôtes ; retour de paiement jamais cru sur parole.
- Uploads : taille, type réel, stockage hors racine exécutable, nom
  régénéré, accès par URL signée si privé.
- Énumération : réponses identiques compte existant ou non, codes à usage
  unique courts, hachés, expirant vite, tentatives limitées.
- En-têtes et cookies : CSP adaptée, `HttpOnly`, `Secure`, `SameSite`,
  CORS restreint aux origines réelles, jamais `*` avec identifiants.

## Couche 3 — Contrôles déterministes

Le modèle ne remplace ni les tests ni les scanners à règles :

- Tests automatisés du projet verts, y compris les scénarios d'abus :
  signature de webhook invalide rejetée, montant falsifié ignoré,
  ressource d'autrui refusée, code de réinitialisation réutilisé refusé.
- Recherche de secrets sur le diff et l'historique récent, sortie expurgée.
- Audit des dépendances ajoutées ou mises à jour (provenance, maintenance,
  scripts d'installation, vulnérabilités connues) et lockfile relu.
- Build de production inspecté : aucune clé serveur dans le bundle client,
  aucune variable sensible préfixée publique, source maps décidées en
  connaissance de cause.
- Configuration d'hébergement relue : variables par environnement,
  portée minimale, journaux sans données personnelles ni jetons.

## Automatisation CI, si elle est décidée

- Une GitHub Action de revue IA consomme une clé API facturée à l'usage :
  budget et fréquence décidés avant activation, jamais « à chaque commit »
  par défaut. Le coût par pull request est rapporté, pas découvert.
- La clé vit uniquement dans les secrets du dépôt, créée et collée par
  l'utilisateur dans le formulaire sécurisé ; jamais dans le chat, le code
  ou un fichier de workflow.
- Épingler les actions par empreinte de commit immuable, pas par branche
  mobile ni étiquette mutable ; permissions du jeton au minimum
  (`contents: read`, `pull-requests: write` si commentaire voulu).
- Une revue IA en CI n'est pas durcie contre l'injection de prompt :
  pull requests de confiance seulement, approbation manuelle obligatoire
  pour les contributeurs externes avant exécution des workflows.
- Les commentaires automatiques ne contiennent ni secret ni donnée
  personnelle ; les artefacts de résultats ont une rétention courte.

## Contextes de l'utilisateur

- [boulangerie] : prix et totaux recalculés côté serveur, commande confirmée
  sans numéro visible par le client, nom personnel jamais affiché, admin
  et base inaccessibles depuis le navigateur, WhatsApp comme canal de
  confirmation et non comme preuve de paiement.
- Concours d'éloquence : inscription et statut de paiement vérifiés côté
  serveur auprès du prestataire, webhook signé et idempotent, code de
  réinitialisation Gmail à usage unique et courte durée, rôles admin
  séparés du public, aucun contenu de test en production.
- Richo et ClientPlus : clés de fournisseurs côté serveur uniquement,
  quotas et coûts bornés par utilisateur, fichiers générés privés par
  défaut, connecteurs avec les identifiants de l'utilisateur seulement,
  aucun fournisseur ni jargon technique exposé dans l'interface.
- DOXAMI et boutiques : aucune route de debug ni compte de démonstration
  réintroduit, sessions invalidées après changement sensible, retraits et
  identités jamais automatisés sans le geste de l'utilisateur.

## Seuils de déploiement

- **Bloquant** : secret réel exposé, contournement d'authentification,
  d'autorisation ou de paiement, injection exploitable, upload exécutable,
  webhook non signé accepté. Correction prouvée par test avant déploiement.
- **Correction ou acceptation écrite** : limite de débit absente sur
  surface sensible, énumération, en-têtes retirés, dépendance vulnérable
  atteignable.
- **Noté** : durcissement sans chemin d'exploitation montré.
- « Aucune faille trouvée » se rapporte comme « aucune faille trouvée par
  ces trois couches sur ce périmètre », avec les zones non vérifiées
  nommées. Jamais « zéro pirate », jamais « sécurisé » sans périmètre.

## Rapport

```
Verdict avant déploiement: BLOQUÉ|CORRECTIONS|OK — <projet, diff, date>
Périmètre et autorisation: <cibles, environnements, exclusions>
Couche IA: <findings avec acteur→entrée→impact, faux positifs écartés>
Angles morts vérifiés à la main: <débit, redirections, uploads, énumération>
Contrôles déterministes: <tests, secrets, dépendances, build, config>
Coût de la revue: <abonnement ou usage API, par exécution si CI>
Non vérifié: <zones hors portée et pourquoi>
```
