---
name: pwa-storage-persistence-eviction
description: >
  Use when a PWA stores meaningful data locally: Cache Storage vs IndexedDB roles, storage quotas and navigator.storage.estimate/persist, browser eviction policies including Safari, backup and export strategies. Not for the offline action queue itself (use pwa-background-sync-offline-queue).
---

# PWA : stockage local, quotas et éviction par le navigateur

## Choisir le bon stockage
- Cache Storage : réponses HTTP (pages, assets, images) gérées par le
  service worker ; fait pour servir hors ligne, pas pour des données métier.
- IndexedDB : données structurées et transactionnelles (commandes en attente,
  catalogue local, préférences riches) ; le choix par défaut pour le métier.
- localStorage : petits réglages synchrones seulement ; bloquant, limité
  (~5 Mo), inaccessible depuis le service worker.
- Cookies : session serveur, pas un stockage applicatif.

## Quotas : mesurer, ne pas deviner
```js
const { usage, quota } = await navigator.storage.estimate();
```
- Chrome accorde une part généreuse du disque, partagée entre origines du
  même site ; Safari est nettement plus restrictif.
- Afficher l'usage dans un écran de réglages si l'app stocke beaucoup
  (médias hors ligne) et proposer de libérer l'espace.
- Tester le dépassement : `QuotaExceededError` doit être attrapée et
  expliquée, jamais laisser l'app planter en silence pendant une écriture.

## Éviction : le navigateur peut tout effacer
Sous pression de stockage, les navigateurs suppriment les données des
origines les moins utilisées, service worker compris. Safari purge en plus
les sites non visités depuis environ 7 jours ; une PWA installée est mieux
protégée, sans garantie contractuelle.
Demander la persistance quand les données le justifient :
```js
if (navigator.storage && navigator.storage.persist) {
  const granted = await navigator.storage.persist();
}
```
Chrome accorde selon des signaux d'engagement (installation, usage) ;
Safari peut refuser. Le refus doit dégrader l'expérience, pas la casser.

## Concevoir pour la perte possible
1. Toute donnée irremplaçable part vers le serveur dès que le réseau le
   permet ; le local est un cache et une file, pas l'original unique.
2. Export manuel : fichier JSON/CSV téléchargeable ou partageable
   (WhatsApp, e-mail) pour les données créées hors ligne longtemps.
3. Détecter un stockage vidé au démarrage (base absente alors qu'un compte
   existait) et réamorcer depuis le serveur avec un message clair.
4. Versionner le schéma IndexedDB et tester les migrations : une migration
   ratée équivaut à une éviction, mais de votre fait.

## Hygiène de l'espace
- Expirer les caches d'images et de contenu ancien ; un cache qui ne fait
  que grossir finit évincé en bloc, y compris ce qui comptait.
- Séparer les caches par criticité : coquille applicative et file d'actions
  d'abord, médias de confort ensuite et sacrifiables.
- Ne pas stocker de médias lourds « au cas où » sur des téléphones pleins :
  proposer le téléchargement hors ligne comme choix explicite avec son poids.

## Confidentialité
Le stockage local est lisible par quiconque a l'appareil déverrouillé :
minimiser les données sensibles, chiffrer ce qui doit rester, et vider à la
déconnexion sur les appareils partagés, fréquents en contexte familial ou
professionnel.

## Critères de validation
- `estimate()` affiché et cohérent avec les données réelles.
- Éviction simulée (effacer les données du site) : réamorçage propre.
- Écriture en quota dépassé : message clair, aucune corruption.
- Export des données locales fonctionnel et testé.
