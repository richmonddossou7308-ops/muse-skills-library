---
name: sous-domaine-gratuit-eligibilite
description: "Use when: choosing a free subdomain (EU.org, is-a.dev, JS.org, DNSHE, DuckDNS) and checking eligibility, commercial-use bans, review delays and revocation risk before promising it to a client. Not for: registering a paid domain or claiming a free name is owned property."
---

# Sous-domaine gratuit : éligibilité réelle avant promesse

Skill originale, vérifiée le 13 décembre 2026 sur les pages officielles
ou dépôts officiels de chaque service. Un sous-domaine gratuit n'est
jamais un domaine possédé : le parent peut le révoquer, et la plupart
interdisent l'usage commercial. Ne jamais le vendre à un client comme
« son domaine ».

## Quand l'utiliser / quand éviter

Use when: un projet sans budget veut une adresse plus propre que
`*.vercel.app`, ou quand on hésite entre EU.org, is-a.dev, JS.org,
DNSHE et DuckDNS. Éviter pour une marque commerciale durable :
passer alors au domaine payant pas cher ou au pack étudiant.

## Le verdict par service (13 déc. 2026)

- **EU.org** (nic.eu.org) : gratuit depuis 1996, délégation NS réelle
  (peut devenir une zone Cloudflare), pas d'expiration annoncée.
  Mais validation humaine bénévole, petits sites commerciaux
  seulement tolérés avec forte incitation à acheter un vrai domaine,
  et les approbations sont rapportées quasi arrêtées depuis 2023
  avec des attentes de mois/années. Verdict : demander en arrière-plan
  pour un projet non commercial, ne jamais en dépendre pour une date.
- **is-a.dev** : `nom.is-a.dev` par pull request GitHub (fichier JSON),
  revue 24-72 h annoncée. Conditions : personne physique, projet lié
  au développement logiciel, non commercial ; NS seulement après
  30 jours et au cas par cas. Verdict : portfolio développeur oui,
  boutique/boulangerie non — refus ou révocation probables.
- **JS.org** : `nom.js.org` par pull request, CNAME seulement.
  Réservé aux projets directement liés à l'écosystème JavaScript
  (paquet npm, outil JS) ; portfolios et pages personnelles refusés.
  Verdict : uniquement pour un vrai outil JS public.
- **DNSHE** (skill dnshe-freedomains) : sous-domaines us.ci, cc.cd,
  de5.net, ccwu.cc avec DNS complet et API, renouvellement gratuit
  dans la fenêtre prévue. Le plus souple techniquement, mais suffixe
  peu crédible pour une marque et parent hors de contrôle.
- **DuckDNS** (skill duckdns-setup) : DDNS pour IP dynamique,
  pas une adresse de marque.

## Étapes concrètes

1. Classer le projet : commercial ou non, lié au dev/JS ou non,
   date limite dure ou non. Ce classement élimine 80 % des options.
2. Commercial + date dure = aucun de ces services : rester sur le
   sous-domaine de l'hébergeur ou acheter le domaine.
3. Non commercial dev : is-a.dev (site déjà en ligne et complet
   avant la PR, sinon refus). Outil JS : JS.org. Projet perso/asso
   sans urgence : EU.org en parallèle, DNSHE en immédiat.
4. Préparer les enregistrements avant la demande (EU.org exige des
   nameservers déjà configurés ; is-a.dev/JS.org un site vivant).
5. Après acceptation : brancher HTTPS chez l'hébergeur, tester,
   noter la date et le risque de révocation dans le dossier projet.
6. Garder l'URL hébergeur comme repli et ne pas imprimer le
   sous-domaine gratuit sur des supports durables (affiches, QR).

## Pièges

- Promettre `[boulangerie].is-a.dev` ou `.js.org` : inéligible
  (commercial, hors écosystème JS), perte de temps et de crédibilité.
- Compter sur EU.org pour un lancement daté : file bénévole imprévisible.
- Mettre un e-mail professionnel critique sur un parent gratuit.
- Oublier le renouvellement DNSHE : le nom peut disparaître.

## Critères testables

- Choix justifié par écrit avec la clause d'éligibilité citée et datée.
- Adresse résout en HTTPS et le repli hébergeur fonctionne.
- Aucun support imprimé ne dépend uniquement du nom gratuit.

## Prérequis, prix et limites du gratuit

- Tous : 0 $, sans carte, mais revue humaine et révocation possible.
- Aucun compte n'est créé par cette skill : inscription seulement
  avec l'accord explicite de l'utilisateur.
- Mobile-first si interface : 360 px d'abord, zéro débordement.

## Livrable attendu

Un verdict daté par service, la demande préparée si éligible,
et l'alternative payante chiffrée si le projet est commercial.

## Checklist de mise en production

- Éligibilité relue sur la page officielle le jour de la demande.
- Site cible en ligne et complet avant toute pull request.
- HTTPS actif, repli testé, risque de révocation écrit au client.
- Secrets absents du dépôt public (fichier JSON is-a.dev visible de tous).
