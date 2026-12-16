---
name: candidature-programme-mainteneur-oss-credits
description: "Préparer une candidature honnête à un programme de soutien aux mainteneurs open source (crédits API, abonnement offert, accès sécurité, type Codex for OSS) : vérifier l'éligibilité officielle, mesurer les métriques publiques réelles du dépôt, rédiger les réponses courtes sans gonfler étoiles ni téléchargements, et ne soumettre qu'après accord explicite du mainteneur. Ne pas utiliser pour une subvention documentaire/fondation (grant-proposal-writer), un concours/hackathon, ni pour créer de faux comptes ou métriques."
---

# Candidature programme mainteneur OSS (crédits et accès)

## Quand l'utiliser
- Un programme officiel offre crédits API, abonnement ou accès sécurité aux mainteneurs OSS.
- Il faut décider si un dépôt public a une chance honnête avant de candidater.
- Il faut préparer les réponses du formulaire (souvent 500 caractères par champ).

## Quand ne pas l'utiliser
- Subvention de fondation ou fonds documentaire : `grant-proposal-writer`, `grants`.
- Concours, hackathon, prix : suivre les règles du concours, pas cette skill.
- Jamais pour gonfler étoiles/téléchargements, créer des comptes multiples ou partager un avantage personnel non transférable.

## Méthode
1. **Source officielle d'abord** : page du programme, formulaire public, conditions. Noter date de vérification. Distinguer ce que la page marketing promet et ce que les conditions garantissent (souvent : sélection discrétionnaire, avantages « may receive », durée/périmètre variables).
2. **Éligibilité exacte** : rôle exigé (mainteneur principal/core, accès en écriture), dépôt et profil publics, compte du fournisseur requis, pays exclus documentés ou simple clause « void where prohibited ». Aucun seuil chiffré inventé : si le programme n'en publie pas, le dire.
3. **Avantages exacts** : durée, montant de crédits seulement s'il est officiel, accès conditionnels et revues séparées, renouvellement annoncé ou non, caractère personnel/non transférable/sans valeur monétaire, expiration si non activé.
4. **Métriques publiques mesurées le jour même** : étoiles, forks, commits, releases, date de création, licence affichée. Copier les chiffres réels, même faibles. Un jeune dépôt se présente sur la valeur écosystème, pas sur une adoption imaginaire.
5. **Faiblesses à traiter avant candidature** : licence absente ou floue (surtout si contenu collecté/adapté de tiers : licence par source, aucune licence globale mensongère), README sans installation/exemples, pas de CONTRIBUTING, pas de release, description de dépôt vide, profil GitHub non public.
6. **Renforcement préalable** : licence claire sur le travail propre, note de licences tierces, README avec usage et limites, CONTRIBUTING, première release taguée, description + sujets GitHub, issues/PR traitées visiblement. Sans promettre l'acceptation.
7. **Rédaction courte et vérifiable** : chaque affirmation doit être prouvable sur le dépôt public. Dire l'âge réel du projet et l'adoption réelle. Expliquer l'usage des crédits limité à la maintenance (revue de PR, triage, releases, automatisation), jamais revente ni partage.
8. **Champs personnels jamais inventés** : email du compte fournisseur, identifiant d'organisation, nom exact = marqueurs explicites de champ personnel, saisis par lui dans le formulaire officiel, jamais dans un chat.
9. **Soumission = accord explicite** : préparer le brouillon, le montrer, attendre le oui nommé sur le programme et le dépôt exacts. Une candidature par personne ; pas de comptes multiples.
10. **Après soumission** : noter date, dépôt, champs envoyés ; examen souvent en continu, notification par email aux seuls sélectionnés ; aucun délai promis si non publié. Si refus ou silence, améliorer le dépôt et ne re-candidater que si le programme l'autorise.

## Pièges
- Confondre un ancien fonds (montant global, bourses maximales) avec le montant promis à chaque candidat.
- Présenter un export/collecte de contenu tiers comme une œuvre originale sous licence libre globale.
- Candidater avec un dépôt privé, un profil privé ou un rôle de simple contributeur quand le programme exige mainteneur principal/core.
- Utiliser un accès sécurité pour scanner des dépôts qu'on ne possède pas ou sans autorisation : interdit par les conditions type Codex for OSS, révocation possible.
- Croire qu'un pays non listé est éligible : vérifier les conditions du fournisseur et la clause territoriale.

## Critères de réussite
- Verdict sourcé : officiel ou non, éligibilité, avantages, limites, date de vérification.
- Chances honnêtes chiffrées par les métriques publiques réelles, faiblesses nommées.
- Brouillon prêt à copier, champs sous la limite de caractères, placeholders personnels clairs.
- Rien soumis sans accord explicite ; aucune métrique gonflée.

## Grille de lecture des conditions
- « Selected maintainers receive » sur la page marketing ne vaut pas garantie.
- Les conditions disent souvent : avantages accordés à la seule discrétion du fournisseur.
- Durée, périmètre et calendrier peuvent varier selon candidat, dépôt ou cas d'usage.
- Crédits et accès sécurité : bénéfices optionnels, revue séparée possible.
- Avantages personnels, limités, non transférables, sans valeur monétaire.
- Expiration possible si le bénéfice n'est pas activé dans le délai indiqué.
- Révocation possible : informations fausses, comptes multiples, partage, abus.
- Le fournisseur peut modifier, suspendre ou arrêter le programme à tout moment.
- Taxes et obligations locales : à la charge du bénéficiaire.
- Clause territoriale type « void where prohibited » : vérifier son pays avant de promettre.

## Préparation du dépôt, ordre utile
1. Description du dépôt exacte et à jour (chiffres du README = chiffres affichés).
2. Sujets GitHub pertinents, site ou démo si réel.
3. README : quoi, pour qui, installation, exemple minimal, limites honnêtes.
4. Licence du travail propre ; note séparée pour tout contenu tiers et sa licence d'origine.
5. CONTRIBUTING : format des contributions, critères d'acceptation, sécurité, licences.
6. CODE_OF_CONDUCT et SECURITY.md si le projet reçoit des contributions externes.
7. Première release taguée avec notes de version vérifiables.
8. Issues étiquetées, PR traitées, changelog tenu : preuves de maintenance active.
9. Profil du mainteneur public, rôle visible dans l'historique des commits.
10. Aucune métrique achetée ou simulée : la fraude fait révoquer le bénéfice.

## Rédaction des champs courts
- Une affirmation par phrase, toutes vérifiables sur le dépôt public.
- Chiffres datés : « mesuré le <date> », étoiles et forks réels même faibles.
- Âge du projet dit franchement ; un jeune dépôt plaide la valeur écosystème.
- Usage des crédits : maintenance seulement, exemples concrets (revue PR, triage, releases).
- Accès sécurité : uniquement ses propres dépôts ou dépôts autorisés par écrit.
- Contexte personnel bref : qui maintient, où, pourquoi ce projet compte localement.
- Compter les caractères avant soumission ; viser sous la limite, pas au ras.
- Relire dans la langue du formulaire ; pas de superlatifs non prouvés.

## Décision de candidater ou d'attendre
- Candidater tôt si : dépôt public actif, rôle clair, angle écosystème défendable.
- Attendre si : licence floue sur du contenu tiers, README trompeur, profil privé.
- Attendre aussi si le compte fournisseur ou l'identifiant d'organisation manquent.
- Un refus silencieux n'est pas une sanction ; améliorer puis voir si re-candidature permise.
- Ne jamais candidater deux fois avec des identités différentes pour doubler le bénéfice.
