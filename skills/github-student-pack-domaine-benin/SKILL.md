---
name: github-student-pack-domaine-benin
description: "Use when: a verified student wants the free one-year domain from the GitHub Student Developer Pack (Namecheap .me, .TECH, Name.com) and needs the application steps, proof documents and renewal trap explained. Not for: non-students, organisations, or promising a free domain forever."
---

# GitHub Student Developer Pack : le domaine gratuit 1 an, démarche Bénin

Skill originale, vérifiée le 13 décembre 2026. C'est la seule voie
gratuite légitime vers un vrai domaine propre (enregistré, DNS complet,
transférable) pour un étudiant — mais pour un an seulement.

## Quand l'utiliser / quand éviter

Use when: l'utilisateur est étudiant inscrit (ex. INSTI Lokossa,
UNSTIM) avec un compte GitHub personnel et veut un domaine propre
sans payer la première année. Éviter si le nom doit durer sans budget
de renouvellement : prévoir le prix de l'année 2 dès le départ.

## Ce que le pack donne (vérifié déc. 2026)

- Namecheap : un domaine `.me` + un certificat SSL, 1 an.
- .TECH : un domaine `.tech` standard, 1 an.
- Name.com : un domaine parmi 25+ extensions (dont .dev, .app selon
  l'offre du moment), durée selon l'offre affichée.
- Les offres partenaires changent : la page officielle du pack
  (education.github.com/pack) fait foi le jour de la réclamation.
- Aucune de ces offres ne se renouvelle gratuitement : l'année 2
  se paie au prix normal du registrar, sauf transfert ailleurs.

## Démarche pas à pas

1. Compte GitHub personnel (jamais un compte d'organisation),
   13 ans ou plus, inscription dans un programme diplômant.
2. Ajouter et vérifier l'e-mail étudiant si l'établissement en donne
   un (Settings → Emails) ; sinon préparer une preuve datée :
   carte d'étudiant avec date d'inscription courante, emploi du
   temps, relevé ou attestation d'inscription.
3. Settings → Education benefits → Start an application ; choisir
   l'établissement, joindre la preuve lisible, soumettre.
4. Attendre la validation GitHub (aucun délai officiel garanti ;
   ne pas promettre de date). Re-vérification périodique ensuite.
5. Une fois approuvé : ouvrir la page du pack, réclamer UNE offre
   domaine en la liant à un projet réel et daté, pas « au cas où » :
   l'année gratuite court dès l'enregistrement.
6. Choisir le nom comme un nom durable (marque + extension sobre),
   activer la protection WHOIS gratuite, noter la date d'expiration
   et le prix de renouvellement dans le dossier projet.
7. Brancher le domaine chez l'hébergeur (Cloudflare Pages/Netlify),
   HTTPS, redirections www/apex, puis seulement communiquer l'URL.

## Pièges

- Réclamer le domaine sans projet prêt : l'année gratuite brûle.
- Croire le renouvellement gratuit : piège classique, chiffrer
  l'année 2 (transfert vers Cloudflare Registrar/Porkbun souvent
  moins cher que le renouvellement Namecheap).
- Preuve floue ou non datée : refus et délais.
- Mettre le domaine étudiant personnel au nom d'un client : le
  compte et le bénéfice sont personnels, régler la propriété par écrit.

## Critères testables

- Statut étudiant approuvé visible dans les réglages GitHub.
- Domaine enregistré, WHOIS protégé, expiration notée avec rappel
  à J-60 pour décider renouveler/transférer/abandonner.
- Site en HTTPS sur le domaine, repli hébergeur conservé.

## Prérequis, prix et limites du gratuit

- 0 $ la première année, sans carte pour la candidature ; le
  registrar peut demander un moyen de paiement selon l'offre —
  ne jamais saisir de carte sans accord explicite.
- Aucun compte n'est créé par cette skill sans accord de l'utilisateur.
- Mobile-first si interface : 360 px d'abord, zéro débordement.

## Livrable attendu

Candidature soumise ou prête à soumettre avec preuve, choix
d'extension justifié, et plan année 2 chiffré.

## Checklist de mise en production

- Preuve datée et lisible, e-mail étudiant vérifié si disponible.
- Nom choisi durable, expiration et renouvellement écrits.
- DNS/HTTPS testés, secrets hors dépôt, rappel J-60 posé.
