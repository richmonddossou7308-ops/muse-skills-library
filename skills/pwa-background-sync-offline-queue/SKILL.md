---
name: pwa-background-sync-offline-queue
description: >
  Use when a PWA must queue user actions offline (orders, forms, messages) and send them when connectivity returns: IndexedDB outbox, Background Sync API registration, online-event fallback, retry and idempotency. Not for caching pages/assets (use pwa-quality) or native Flutter sync.
---

# PWA : file d'actions hors ligne et Background Sync

## Le problème
L'utilisateur valide une commande, le réseau coupe, la requête échoue et
l'action est perdue. La solution : enregistrer l'intention localement d'abord,
l'envoyer ensuite, et ne confirmer qu'après l'accusé du serveur.

## Architecture
1. À la soumission : écrire l'action dans IndexedDB (store `outbox`) avec un
   UUID, le corps de la requête, et un statut `pending`.
2. Tenter l'envoi immédiat ; en cas d'échec réseau, enregistrer une sync :
   `registration.sync.register('outbox')` si l'API existe.
3. Le service worker écoute l'événement `sync`, vide la file dans l'ordre,
   supprime chaque entrée après réponse 2xx du serveur.
4. Repli universel : écouter l'événement `online` et le retour au premier plan
   (`visibilitychange`) dans la page, car Background Sync n'existe pas partout.

## Support réel, à dire honnêtement
- Chrome/Edge Android et desktop : Background Sync disponible.
- Safari iOS : pas de Background Sync ; la file part à la prochaine ouverture
  de la PWA avec réseau. L'interface doit le refléter (« en attente d'envoi »).
- Firefox : support partiel/historique variable ; toujours garder le repli.

## Code essentiel (service worker)
```js
self.addEventListener('sync', (event) => {
  if (event.tag === 'outbox') event.waitUntil(flushOutbox());
});
async function flushOutbox() {
  const items = await idbGetAll('outbox'); // triés par date de création
  for (const item of items) {
    const res = await fetch(item.url, {
      method: item.method,
      headers: { 'Content-Type': 'application/json',
                 'Idempotency-Key': item.id },
      body: JSON.stringify(item.body),
    });
    if (res.ok) await idbDelete('outbox', item.id);
    else if (res.status >= 400 && res.status < 500) {
      await markRejected(item, res.status); // ne pas réessayer à l'infini
    } else throw new Error('retry'); // 5xx/réseau : le navigateur réessaiera
  }
}
```
Rejeter la promesse de `waitUntil` signale au navigateur de réessayer plus
tard avec son propre backoff ; la résoudre après un échec abandonne la file.

## Idempotence et doublons
- Chaque action porte une clé d'idempotence stable (son UUID) ; le serveur
  déduplique. Sans cela, un envoi réussi mais non confirmé crée un doublon.
- Les 4xx (validation, conflit) ne doivent pas boucler : marquer l'action
  rejetée et l'afficher à l'utilisateur avec une action possible.
- Ordre : FIFO pour les actions liées (créer puis modifier) ; les actions
  indépendantes peuvent partir en parallèle limité.

## UX de la file
- Compteur visible « 2 envois en attente », détail consultable, bouton
  « Réessayer maintenant » quand le réseau est revenu.
- Ne jamais afficher « Commande confirmée » avant l'accusé serveur ; afficher
  « Commande enregistrée sur l'appareil, envoi dès que possible ».
- Conserver la file après fermeture de l'onglet : IndexedDB, pas mémoire ni
  localStorage (synchrone, petit, pas transactionnel).

## Pièges
- Le service worker ne peut pas lire le DOM ni localStorage : tout passe par
  IndexedDB ou Cache Storage.
- Jetons d'authentification expirés pendant l'attente : rafraîchir avant
  l'envoi ou marquer l'action « connexion requise » plutôt que la perdre.
- Periodic Background Sync (rafraîchir du contenu) exige une PWA installée et
  un engagement suffisant ; ne pas en dépendre pour des actions critiques.

## Critères de validation
- Hors ligne : 3 actions créées, onglet fermé, réseau rétabli, les 3 partent.
- Serveur qui répond 500 puis 200 : un seul effet métier, grâce à l'idempotence.
- Action invalide (400) : visible, non bouclée, corrigeable ou supprimable.
- Sur iPhone : le message d'attente est exact, aucun faux « envoyé ».
