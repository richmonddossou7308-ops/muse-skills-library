---
name: diagnostic-connexion-api-agent-design
description: >-
  Use when an AI design or coding-agent application cannot reach the internet
  or its model API: BYOK connection test fails, model list is empty, local CLI
  is not detected, Docker/WSL differs from the browser, or HTTP 401, 403, 404,
  400, 422, 429, 524 or timeout errors appear. Diagnose without ever asking
  the user to paste an API key in chat. Do not use to bypass provider limits,
  region restrictions, quotas or account controls.
---

# Diagnostic connexion API d'un agent design

## Règle de sécurité

Ne jamais demander, recevoir, répéter ou journaliser une clé API dans le chat.
L'utilisateur saisit ou recolle sa clé uniquement dans l'interface du
fournisseur, l'application locale ou un coffre sécurisé. Pour diagnostiquer,
demander seulement : le mode utilisé, le fournisseur, le protocole choisi,
l'URL de base sans secret, l'identifiant exact du modèle, le code HTTP et le
message d'erreur expurgé.

## Identifier le mode exact

Quatre modes ne partagent ni réseau, ni PATH, ni certificats :

1. **Cloud hébergé** : compte du service, crédits, région et plan décident.
2. **BYOK** : protocole + URL de base + modèle + clé du même fournisseur.
3. **Agent CLI local** : l'agent doit être installé, connecté et visible dans
   le PATH de l'application graphique, pas seulement du terminal.
4. **Docker / WSL2 / source** : DNS, proxy, variables et `localhost` diffèrent
   de l'hôte ; un runtime absent dans le conteneur n'est pas réparé par une
   nouvelle clé.

## Lire le code HTTP

| Code | Cause probable | Vérification |
| --- | --- | --- |
| 401 | Clé fausse, révoquée, espaces, préfixe ajouté, autre plateforme | Recopier depuis la console du fournisseur, preset identique |
| 403 | Région, modèle non activé, solde, plan, workspace | Console fournisseur : droits, solde, espace de travail |
| 404 | `/v1` manquant ou doublé, ID modèle marketing | Comparer URL et ID API à la doc du fournisseur |
| 400 / 422 | Protocole incompatible avec l'endpoint | Aligner Chat Completions, Responses ou Messages |
| 429 | Quota ou limite temporaire | Distinguer solde épuisé et fenêtre de limite |
| 524 / timeout | Requête longue, flux coupé, réseau instable | Streaming, prompt court, contexte réduit |
| Liste vide | Fournisseur injoignable ou aucun modèle autorisé | Test de connexion, proxy, permissions du compte |

## Le trio à aligner

La majorité des échecs BYOK vient d'un trio incohérent :

1. **Fournisseur et protocole** : OpenAI, Anthropic, Gemini, Azure, Ollama ou
   endpoint compatible OpenAI ne sont pas interchangeables.
2. **URL de base exacte** : pas d'URL de tableau de bord, pas de chemin de
   complétion ajouté deux fois, pas de slash inventé.
3. **Identifiant modèle exact** : l'ID API accessible au compte, pas le nom
   commercial affiché sur une page marketing.

Changer un seul élément à la fois et relancer le test de connexion intégré.

## Réseau : navigateur contre application

« Ça marche dans le navigateur » ne prouve rien pour une app desktop, Node,
WSL2 ou Docker. Comparer dans le même environnement que l'application :

- proxy système hérité ou non, variables `HTTP_PROXY` / `HTTPS_PROXY` ;
- DNS et résolution du domaine du fournisseur ;
- pare-feu, VPN, filtrage TLS, certificat d'entreprise ;
- heure système, car une horloge fausse casse TLS et les signatures ;
- dans Docker, `localhost` désigne le conteneur, pas la machine hôte ;
- les URL pointant vers des IP privées peuvent être bloquées volontairement
  contre les SSRF : c'est un garde-fou, pas un bug à contourner. Un hôte
  interne légitime s'autorise explicitement côté administrateur du
  déploiement, jamais en élargissant l'accès au hasard.

## Agent local non détecté

- Lancer l'agent une fois dans le terminal système et terminer sa connexion.
- Vérifier que l'application graphique voit le même PATH ; au besoin indiquer
  le chemin complet du binaire dans les réglages.
- Attention aux homonymes de commandes système qui masquent le binaire de
  l'application sur macOS et WSL2.
- Clé acceptée mais aucun fichier modifié : vérifier le runtime d'exécution
  des outils dans le backend, surtout en installation source ou Docker.

## Ordre de diagnostic

1. Mode exact et version de l'application.
2. Code HTTP et message expurgé.
3. Trio fournisseur/protocole + URL de base + ID modèle.
4. Compte : région, solde, quota, modèle activé, workspace.
5. Réseau du même environnement : proxy, DNS, VPN, TLS, horloge.
6. Runtime local : agent connecté, PATH, backend d'outils présent.
7. Test minimal : prompt court, streaming activé, aucun gros fichier.
8. Logs de diagnostic exportés seulement après retrait de tout secret.

## Limites honnêtes

Un diagnostic ne contourne ni quota, ni restriction régionale, ni solde
épuisé, ni modèle exclu du plan. Si le fournisseur refuse, la voie légale est
de corriger le compte, choisir un modèle accessible, ou utiliser un agent
local déjà connecté. Ne jamais proposer de clé partagée, de proxy gris ou de
rotation de clés pour dépasser les limites.
