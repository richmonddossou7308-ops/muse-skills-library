---
name: web-push-vapid-notifications
description: >
  Use when implementing Web Push for a website or PWA: VAPID key pair, PushManager subscription, permission UX, server sending with payload encryption, subscription rotation and cleanup, iOS installed-PWA constraint. Not for native FCM/APNs in Flutter or Capacitor apps.
---

# Web Push avec VAPID : de l'abonnement à l'envoi

## Les pièces du système
1. Le navigateur crée un abonnement (endpoint unique chez le fournisseur push).
2. Le serveur signe ses envois avec une paire de clés VAPID : la clé publique
   est donnée au navigateur, la clé privée reste sur le serveur, secrète.
3. Le service worker reçoit l'événement `push` et affiche la notification.
Sans service worker actif, pas de Web Push : c'est une fonction de PWA.

## Générer et garder les clés VAPID
- Générer une fois par application (bibliothèque `web-push` côté Node, ou
  équivalent) ; stocker la clé privée en secret serveur, jamais dans le dépôt
  ni dans le code client.
- Changer de clés invalide tous les abonnements existants : traiter la paire
  comme une identité durable, la sauvegarder comme un secret de production.
- Le `subject` VAPID est un contact (`mailto:` ou URL https) exigé par
  certains fournisseurs ; le renseigner proprement.

## S'abonner côté client
```js
const reg = await navigator.serviceWorker.ready;
const sub = await reg.pushManager.subscribe({
  userVisibleOnly: true, // obligatoire : chaque push doit afficher quelque chose
  applicationServerKey: urlBase64ToUint8Array(VAPID_PUBLIC_KEY),
});
await fetch('/api/push/subscriptions', {
  method: 'POST', headers: {'Content-Type': 'application/json'},
  body: JSON.stringify(sub),
});
```
- Demander la permission après un geste explicite et une explication de la
  valeur (« Recevoir l'état de votre commande »), jamais au chargement.
  Un refus navigateur est quasi définitif : ne pas le gaspiller.
- iOS : uniquement pour une PWA installée sur l'écran d'accueil (16.4+) ;
  détecter et guider plutôt que d'échouer en silence.

## Envoyer côté serveur
- Utiliser une bibliothèque éprouvée pour le chiffrement du payload
  (aes128gcm) et la signature VAPID ; ne pas implémenter la crypto à la main.
- Payload petit (< 4 Ko) : titre, corps court, URL de destination, icône.
  Aucune donnée sensible : le contenu transite par le fournisseur push et
  s'affiche sur écran verrouillé.
- Réglages utiles : `TTL` (durée de conservation si l'appareil est hors
  ligne), `urgency` (high seulement si c'est vrai), `topic` pour remplacer
  une notification précédente du même sujet plutôt que les empiler.

## Afficher et réagir dans le service worker
```js
self.addEventListener('push', (e) => {
  const data = e.data ? e.data.json() : {};
  e.waitUntil(self.registration.showNotification(data.title || 'Notification', {
    body: data.body, icon: '/icons/icon-192.png',
    data: { url: data.url || '/' },
  }));
});
self.addEventListener('notificationclick', (e) => {
  e.notification.close();
  e.waitUntil(clients.openWindow(e.notification.data.url));
});
```
`userVisibleOnly` engage à afficher une notification à chaque push ; les
push silencieux répétés font révoquer la permission par le navigateur.

## Hygiène des abonnements
- Réponse 404/410 à l'envoi = abonnement mort : le supprimer côté serveur.
- Écouter `pushsubscriptionchange` pour réabonner et mettre à jour le serveur
  quand le navigateur fait tourner l'endpoint.
- Un utilisateur = plusieurs abonnements possibles (téléphone, ordinateur) :
  modéliser une table d'abonnements, pas un champ unique sur l'utilisateur.
- Désabonnement visible dans les réglages ; respecter immédiatement.

## Critères de validation
- Permission demandée en contexte, refus géré sans relance agressive.
- Push reçu navigateur fermé (service worker), clic ouvre la bonne page.
- Abonnement expiré nettoyé après 410 ; rotation testée.
- Test iPhone : PWA installée, push reçu ; non installée, message clair.
