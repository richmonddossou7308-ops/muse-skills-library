---
name: flutter-offline-first-outbox-sync
description: >
  Use when a Flutter app must keep working without network in Benin or low-coverage areas: local Drift/SQLite source of truth, outbox queue for writes, deferred sync, conflict handling. Not for simple HTTP caching or read-only content (use flutter-use-http-package).
---

# Flutter Offline-First : base locale + outbox + sync différée

## Principe directeur
L'écran ne parle jamais directement au réseau. Il lit et écrit dans la base
locale (Drift sur SQLite, ou sqflite), et un moteur de sync séparé pousse et
tire les changements quand le réseau revient. Résultat : l'app répond en
millisecondes, marche dans un marché sans couverture, et ne perd aucune saisie.

## Quand l'utiliser / quand éviter
- Utiliser : commandes, inscriptions, formulaires terrain, inventaire, notes.
- Éviter : contenu purement lecture (catalogue public) — un cache HTTP suffit.
- Éviter si le serveur impose des transactions temps réel (enchères, chat live).

## Architecture en 4 couches
1. UI (widgets) : observe des `Stream` Drift (`watch()`), jamais de `Future` réseau.
2. Repository : écrit en local d'abord, marque `syncStatus = pending`.
3. Outbox : table des opérations à envoyer, dans l'ordre de création.
4. SyncEngine : vide l'outbox, puis tire les changements serveur (pull).

## Schéma minimal
```sql
CREATE TABLE orders(
  id TEXT PRIMARY KEY,          -- UUID généré côté client, jamais auto-incrément
  payload TEXT NOT NULL,        -- JSON métier
  updated_at INTEGER NOT NULL,  -- epoch ms, horloge client
  sync_status TEXT NOT NULL,    -- pending | synced | conflict
  server_version INTEGER        -- version renvoyée par le serveur
);
CREATE TABLE outbox(
  seq INTEGER PRIMARY KEY AUTOINCREMENT,
  entity TEXT NOT NULL, entity_id TEXT NOT NULL,
  op TEXT NOT NULL,             -- create | update | delete
  body TEXT NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0,
  next_retry_at INTEGER NOT NULL DEFAULT 0
);
```

## Étapes d'implémentation
1. Générer les IDs en UUID v4 côté client : deux téléphones hors ligne ne
   peuvent pas créer la même clé, et le serveur peut dédupliquer sur l'ID.
2. Toute écriture UI = transaction Drift : ligne métier + ligne outbox, atomique.
3. Déclencher la sync sur : retour de connectivité, reprise de l'app
   (`AppLifecycleState.resumed`), et bouton manuel « Synchroniser ».
4. Ne pas se fier à `connectivity_plus` seul : il dit « Wi-Fi connecté », pas
   « internet joignable ». Confirmer par la requête réelle et son timeout court.
5. Envoyer l'outbox en FIFO, un lot à la fois ; marquer `synced` seulement
   après accusé serveur (2xx), jamais avant.
6. Backoff exponentiel avec jitter : 5 s, 15 s, 45 s, 2 min, plafond 15 min.
   Après 8 échecs, laisser en attente visible plutôt que boucler en silence.
7. Pull incrémental : `GET /changes?since=<curseur>` ; stocker le curseur en
   local seulement après application complète du lot.
8. Suppressions : tombstones (`deleted_at`) des deux côtés, sinon un pull
   ressuscite les lignes supprimées hors ligne.

## Conflits : choisir une règle par entité, l'écrire
- Dernier écrivain gagne (horodatage serveur) : acceptable pour notes, profils.
- Fusion champ par champ : quantité, statut suivent des règles métier.
- Serveur gagne : prix, stock, solde — le client ne doit jamais les écraser.
- Conflit visible : garder les deux versions et demander à l'utilisateur
  quand l'enjeu est réel (montant d'une commande déjà payée).

## Idempotence côté serveur (non négociable)
Chaque opération porte une clé d'idempotence (l'UUID d'entité + `op`). Si le
réseau coupe après le traitement mais avant la réponse, le renvoi doit
retourner le même résultat sans créer de doublon. Sans cela, une commande
hors ligne payée deux fois est un bug de conception, pas de malchance.

## UX honnête
- Badge « En attente d'envoi (3) » visible, jamais de faux « Envoyé ».
- État par élément : icône horloge = pending, coche = synced, alerte = conflit.
- Expliquer en français simple : « Vos données sont sur le téléphone et
  partiront dès que le réseau revient. »

## Pièges fréquents
- Horloge du téléphone fausse : comparer les versions serveur, pas l'heure locale.
- Base locale non chiffrée avec données sensibles : SQLCipher si nécessaire.
- Migrations Drift oubliées : tester la migration depuis chaque version publiée.
- Sync en arrière-plan Android tuée par les économiseurs de batterie des
  constructeurs (Transsion/Tecno/Infinix agressifs) : prévoir la reprise au
  premier plan comme chemin principal, WorkManager comme bonus.

## Critères de validation
- Mode avion : créer 5 commandes, tuer l'app, rouvrir, tout est là.
- Réseau rétabli : les 5 partent une seule fois chacune côté serveur.
- Couper le réseau pendant l'envoi : aucun doublon, aucun statut mensonger.
- Deux appareils modifient la même entité hors ligne : la règle de conflit
  choisie s'applique et est observable dans les logs.
