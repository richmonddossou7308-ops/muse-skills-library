---
name: pwa-service-worker-update-flow
description: >
  Use when a deployed PWA serves stale versions or users stay stuck on old builds: service worker lifecycle, waiting worker detection, update prompt UX, skipWaiting risks, versioned cache cleanup, stale HTML prevention. Not for initial PWA setup or manifest work (use enhance-pwa).
---

# PWA : mettre à jour sans coincer les utilisateurs sur l'ancienne version

## Le cycle de vie qui explique tout
Un nouveau service worker s'installe, puis attend (`waiting`) tant que
l'ancien contrôle des onglets ouverts. Sans gestion explicite, l'utilisateur
peut rester des jours sur l'ancien code, ou pire, mélanger ancien HTML et
nouveaux assets.

## Détecter une mise à jour
```js
const reg = await navigator.serviceWorker.register('/sw.js');
reg.addEventListener('updatefound', () => {
  const sw = reg.installing;
  sw.addEventListener('statechange', () => {
    if (sw.state === 'installed' && navigator.serviceWorker.controller) {
      showUpdateBanner(); // une nouvelle version attend
    }
  });
});
```
Vérifier aussi `reg.waiting` au chargement : la mise à jour a pu arriver
pendant une session précédente. Appeler `reg.update()` périodiquement et au
retour au premier plan, car le navigateur ne revérifie pas en continu.

## Appliquer la mise à jour proprement
1. Afficher une bannière non bloquante : « Nouvelle version disponible » +
   bouton « Mettre à jour ». Ne jamais recharger sans prévenir pendant une
   saisie (formulaire, panier, message en cours).
2. Au clic : envoyer `postMessage({type:'SKIP_WAITING'})` au worker en attente.
3. Écouter `controllerchange` une seule fois, puis recharger la page.
4. Garde anti-boucle : un drapeau avant reload, sinon un `controllerchange`
   répété recharge en boucle.

## skipWaiting automatique : tentant, risqué
Activer `skipWaiting()` dès l'installation donne des mises à jour immédiates
mais peut servir un nouveau worker à un ancien HTML déjà chargé, qui demande
des chunks JS supprimés : page blanche. Réservé aux sites simples sans
découpage de code ; sinon, le flux bannière + clic est le choix sûr.

## Caches versionnés et nettoyage
- Nommer chaque cache avec la version du build (`static-v42`) et supprimer
  les anciens dans l'événement `activate` ; sinon le stockage enfle et de
  vieux assets ressurgissent.
- HTML de navigation : stratégie network-first (ou stale-while-revalidate
  avec prudence) pour ne pas servir un index périmé pointant sur des assets
  disparus.
- Assets fingerprintés (hash dans le nom) : cache-first longue durée, ils
  sont immuables par construction.
- API : network-first avec repli cache daté, ou pas de cache du tout pour
  les données personnelles.

## Le piège du fichier sw.js lui-même
- Servir `sw.js` avec `Cache-Control: no-cache` : si le CDN ou le navigateur
  le met en cache, aucune mise à jour n'est jamais détectée.
- Le scope du worker dépend de son emplacement ; un worker sous `/app/sw.js`
  ne contrôle pas `/`. Garder le worker à la racine sauf raison précise.
- Changer le contenu du worker suffit à déclencher la mise à jour ; changer
  seulement les assets sans toucher au worker ne met rien à jour.

## Sortie de secours
Prévoir un mécanisme « kill switch » : une version du worker qui se
désenregistre et vide les caches, déployable si une version cassée part en
production. Le tester avant d'en avoir besoin.

## Critères de validation
- Déployer v2 pendant qu'un onglet v1 est ouvert : bannière, clic, v2 active.
- Aucune perte de saisie en cours pendant la proposition de mise à jour.
- Anciens caches supprimés après activation (vérifier dans DevTools).
- `sw.js` jamais servi depuis un cache HTTP périmé.
