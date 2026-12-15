---
name: revue-securite-diff-introduite
description: "Use when: vérifier qu'un diff n'introduit aucune vulnérabilité nouvelle (auth, secrets, injection, paiement, uploads) avant fusion/déploiement. Not for: audit complet d'un existant ni pentest — ici seul le delta introduit est jugé."
---

# Revue sécurité du delta introduit

Question unique : **ce changement rend-il le système moins sûr qu'avant ?**
Méthode locale originale, sans compte ni scanner hébergé. L'existant non
touché est hors périmètre (le signaler en note, ne pas le mélanger au verdict).

## Périmètre

1. `git diff <base>...<tête>` complet, y compris config, CI, dépendances,
   migrations et fichiers d'environnement d'exemple.
2. `python3 scripts/scan-added-lines.py <base> <tête>` : motifs à risque sur
   les **lignes ajoutées seulement**, sortie expurgée (jamais la valeur d'un
   secret présumé dans le rapport, seulement fichier:ligne et type).
3. Tout nouveau point d'entrée (route, webhook, upload, job, message) est
   inventorié avec : qui peut l'appeler, quelle donnée entre, où elle va.

## Grille de contrôle du delta

- **Secrets** : clé, jeton ou mot de passe en dur, dans un log, un message
  d'erreur, un fichier client ou l'historique Git. Une clé « de test » réelle
  compte comme un secret. Vérifier `.env.example` sans valeur réelle.
- **Authentification** : nouvelle route sans contrôle de session, réinitiali-
  sation affaiblie (code plus long à vivre, réutilisable, renvoyé par l'API,
  énumération d'e-mails), session non invalidée après changement sensible.
- **Autorisation** : contrôle seulement dans l'interface, propriété de la
  ressource non vérifiée côté serveur (IDOR), rôle admin atteignable par un
  paramètre, contournement « temporaire » commenté dans le code.
- **Injection et sortie** : SQL/NoSQL construit par concaténation, HTML non
  échappé, commande shell avec entrée utilisateur, chemin de fichier non
  normalisé (traversée), redirection ouverte, SSRF vers une URL fournie.
- **Argent** : montant, prix, remise ou statut de paiement accepté depuis le
  navigateur ; webhook sans vérification de signature ; rejeu non idempotent ;
  confirmation avant vérification auprès du fournisseur de paiement.
- **Données** : exposition nouvelle de données personnelles dans une réponse
  API, un log ou une page publique ; nom personnel affiché là où seul le nom
  de la marque doit paraître ; rétention ou partage élargis sans raison.
- **Dépendances et CI** : paquet nouveau (provenance, maintenance, script
  d'installation), action CI épinglée par étiquette mutable, permission de
  jeton élargie, secret transmis à un job de pull request externe.
- **Abus** : endpoint coûteux sans limite de débit, envoi d'e-mails/SMS en
  masse déclenchable par un visiteur, upload sans taille ni type contrôlés.

## Contextes de l'utilisateur

- [chaîne] : la clé du fournisseur de modèle ne doit jamais atteindre le
  navigateur, un log ou le repo ; tout connecteur ajouté passe par ses
  propres identifiants, jamais ceux d'un autre service.
- [boulangerie]/concours : paiement Mobile Money vérifié côté serveur, reçu et
  statut jamais falsifiables par le client, admin protégé, code de
  réinitialisation par e-mail à usage unique et courte durée.
- DOXAMI : mêmes règles d'auth ; aucune route de debug ou compte de démo
  réintroduit par un diff.

## Sévérités et seuils

- **Critique** : secret réel exposé, contournement d'auth/paiement,
  injection exploitable. Verdict BLOQUÉ, correction avant tout déploiement ;
  si le secret a été poussé, le considérer compromis : rotation d'abord,
  nettoyage d'historique ensuite (jamais l'inverse seul).
- **Élevée** : IDOR, webhook non signé, XSS stocké, upload exécutable.
  BLOQUÉ jusqu'à correction prouvée.
- **Moyenne** : limite de débit absente sur endpoint sensible, énumération,
  en-têtes de sécurité retirés. Correction requise ou acceptation écrite
  de l'utilisateur.
- **Faible** : durcissement manquant sans chemin d'exploitation montré.
  Noté, non bloquant.
- Aucun finding sans chemin d'exploitation concret : acteur, entrée,
  résultat. « Pourrait être dangereux » sans scénario = question, pas finding.

## Vérification des corrections

Relire le diff net après correction ; tester le scénario d'exploitation
contre la version corrigée (requête refusée, signature invalide rejetée,
montant falsifié ignoré) et citer le résultat. Un correctif qui déplace le
contrôle côté client ne ferme pas le finding.

## Rapport (gabarit)

```
Verdict sécurité delta: BLOQUÉ|CORRECTIONS|OK — base→tête <refs>
Nouveaux points d'entrée: <liste avec acteur/donnée/destination>
Findings: [sévérité] fichier:ligne — acteur→entrée→impact — correction
Notes hors delta: <risques préexistants aperçus, non jugés ici>
Non vérifié: <zones non exécutables localement>
```

Ne jamais publier la valeur d'un secret trouvé, même tronquée au-delà du
préfixe de type ; ne jamais tester une exploitation contre un service tiers
ou un compte qui n'appartient pas à l'utilisateur.
