---
name: colab-operator
description: "Use when operating Google Colab via the official colab CLI from Linux: provision CPU/GPU/TPU session, run Python or shell on the remote VM, check usage, always stop the session. Not for bypassing quotas, multi-account abuse, or promising a premium GPU the plan does not grant."
---

# Opérateur Colab CLI officiel

## Quand l'utiliser / Ne pas l'utiliser
- Use when : lancer un calcul GPU/TPU ponctuel (image, Whisper, entraînement,
  rendu) depuis la machine Linux de Muse via la CLI officielle Google
  `google-colab-cli`, installée par `uv tool install google-colab-cli`.
- Not for : contourner quotas, comptes multiples, keep-alive artificiel,
  promettre une carte premium (G4 96 Go, H100) sans droit vérifié sur le
  compte, ou laisser une session tourner sans surveillance.

## Règles d'or
1. Toujours nommer la session : `colab new -s <nom> --gpu T4`.
2. Toujours vérifier le matériel réellement obtenu : `colab status -s <nom>`
   puis `!nvidia-smi`. Une valeur `--gpu` inconnue peut retomber sur une
   autre carte : ne jamais annoncer une carte sans la sortie réelle.
3. Toujours fermer : `colab stop -s <nom>` à la fin, même en cas d'erreur.
   Une VM inactive brûle des unités de calcul. Pour un job unique,
   `colab run --gpu T4 script.py` provisionne, exécute et libère seul.
4. Gratuit d'abord : T4 par défaut. Cartes premium seulement si le compte
   y a droit et avec accord explicite, en annonçant le coût en unités/heure
   mesuré par `colab usage` avant de lancer.
5. Aucun secret, clé API ni donnée client dans un script envoyé à la VM.

## Authentification
- Première utilisation : `colab usage` affiche une URL Google à approuver
  dans le navigateur du propriétaire du compte, qui saisit ensuite le code
  d'autorisation. L'agent ne saisit jamais mot de passe ni code à sa place
  et ne demande jamais de coller un secret dans le chat.
- Vérifier l'état sans consommer : `colab sessions`, `colab usage`.
- Un 401/403 vient presque toujours des scopes ou de l'identité, pas de
  `colab auth` (qui injecte des identifiants GCP DANS la VM, autre sujet).

## Exécution
- Script local : `colab exec -s <nom> -f script.py`. Code pipé :
  `echo "print(1)" | colab exec -s <nom>`.
- L'état du noyau persiste entre appels `exec` de la même session :
  imports et variables survivent. `colab stop` ou `restart-kernel` réinitialise.
- Dossier de travail distant : `/content`. Fichiers : `colab upload/download`.
- Jamais en agent : `colab repl`, `colab auth`, `colab drivemount`
  interactifs, ni `colab ssh` sans commande (peut créer une VM facturée).

## Récupération
- Session introuvable / 404 / 401 : la VM a été reprise, relister avec
  `colab sessions` et recréer proprement.
- Noyau bloqué : `colab restart-kernel -s <nom>`, sinon stop puis new.
- Refus d'allocation GPU : quota ou droit insuffisant, retomber sur T4
  ou CPU et le dire franchement, sans boucle de réessais agressive
  (3 essais maximum, espacés).

## Vérification avant de rapporter
- Rapporter la carte et la mémoire lues dans `nvidia-smi`, jamais le nom
  demandé. Si Colab a donné une autre carte, le dire tel quel.
- Rapporter le solde d'unités avant/après si le compte est payant
  (`colab usage`), et confirmer la fermeture de la session.
- Un résultat produit sur la VM se télécharge et se vérifie localement
  (taille, durée, résolution) avant d'être présenté comme terminé.

## Limites honnêtes
- Le GPU gratuit n'est pas garanti : disponibilité et limites d'usage
  varient, la session peut être reprise. Ne jamais promettre un délai
  client sur cette ressource.
- La VM est éphémère : tout fichier non téléchargé ou non sauvé sur
  Drive disparaît à la fermeture.
- Windows n'est pas pris en charge par la CLI : Linux/macOS seulement.
  Sur le PC Windows de l'utilisateur, passer par le navigateur Colab.
