---
name: saspay-checkout-integration
description: >
  Use when integrating SASPay hosted checkout for Benin Mobile Money and card payments: creating checkout sessions server-side, return URL vs session re-read verification, webhook secret, sandbox vs live key separation, XOF amounts. Not for Flutterwave (use flutterwave-integration) or generic payment UX.
---

# SASPay : checkout hébergé, vérification et pièges

## Modèle d'intégration
SASPay fournit une page de paiement hébergée : votre serveur crée une session
de checkout (montant, devise XOF, référence marchande, URL de retour),
l'utilisateur paie sur la page SASPay par Mobile Money ou carte, puis revient
sur votre site. Aucune donnée de carte ne transite par votre serveur.

## Clés et environnements
- Une clé secrète API par clé créée, utilisée en jeton Bearer côté serveur
  uniquement ; jamais dans le navigateur, jamais dans une app mobile distribuée.
- Sandbox (`sandbox-api.saspay.me`) et production (`api.saspay.me`) sont
  étanches : une clé live est rejetée en sandbox et inversement (401).
  Un 401 signifie d'abord « mauvaise clé pour cet hôte », pas « compte cassé ».
- Variables d'environnement du déploiement : clé secrète, mode, URL de base,
  secret webhook optionnel ; les définir sur la plateforme d'hébergement,
  pas dans le dépôt.

## Créer une session
1. Côté serveur seulement, après validation du panier ou de l'inscription.
2. Référence marchande unique et stable par commande (par exemple le numéro
   de dossier) : c'est elle qui relie paiement et métier au retour.
3. Montant au format attendu (chaîne décimale type `1100.00`, devise `XOF`) ;
   un 400 signale presque toujours un format de montant ou un champ client
   manquant (nom, e-mail).
4. Conserver l'identifiant de session retourné et l'URL de checkout
   (`checkout_url` ou équivalent selon la réponse) avant redirection.
5. Session non payée = expirée après un délai (environ une heure observée) :
   prévoir de recréer une session plutôt que réutiliser un lien mort.

## Vérifier : la règle d'or
Ne jamais marquer une commande payée sur la seule URL de retour : elle peut
être visitée sans paiement. Deux sources de vérité, dans cet ordre :
1. Webhook signé par le secret webhook, enregistré dans le tableau de bord
   SASPay, traité de façon idempotente par référence.
2. Relecture de la session via l'API après le retour de l'utilisateur ;
   statuts payés reconnus : `paid`, `success`, `successful`, `completed`.
   Tout autre statut = pas encore payé, afficher un état d'attente honnête.
Si le webhook ne peut pas atteindre l'environnement (prévisualisation locale),
la relecture au retour est le repli, pas une preuve par redirection.

## Frais et montant affiché
Le montant débité peut inclure des frais de transaction selon la configuration
du compte (exemple observé : 1 100 XOF + 39 XOF de frais = 1 139 XOF à payer).
Afficher le total exact sur la page de récapitulatif avant redirection, et
vérifier dans le tableau de bord qui supporte les frais, marchand ou client.

## Erreurs et reprises
- 401/403 : clé absente, révoquée, ou du mauvais environnement ; vérifier
  l'hôte appelé avant de régénérer quoi que ce soit.
- 400 : corps de requête, format de montant, champs client requis.
- 429/5xx : attendre et relire l'état avant de recréer ; la première requête
  a pu aboutir malgré le timeout, recréer aveuglément crée des sessions orphelines.
- Redirections désactivées sur les requêtes authentifiées pour ne pas fuiter
  l'en-tête d'autorisation vers un autre hôte.

## Sécurité et conformité
- Clé secrète uniquement en variables d'environnement serveur ; rotation si
  elle a transité par un chat, un log ou un dépôt.
- Journaliser références, montants, statuts ; jamais la clé, jamais de code
  secret Mobile Money (il se compose chez l'opérateur, pas chez vous).
- Page de statut par référence pour le support et les litiges.

## Critères de validation
- Sandbox : session créée, payée en test, statut relu comme payé.
- Retour sans paiement : la commande reste non payée.
- Webhook rejoué deux fois : un seul effet métier.
- Total affiché = total débité, frais compris, en FCFA entiers à l'écran.
