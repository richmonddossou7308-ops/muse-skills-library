# SQLite local avec Expo — données structurées et migrations

SQLite donne requêtes, transactions et intégrité hors ligne — à condition de traiter schéma et migrations comme du code de production, pas comme un cache jetable.

## Quand l'utiliser
Use when: base locale relationnelle expo-sqlite, schéma, migrations, requêtes performantes, synchro avec serveur. Not for: simples préférences (MMKV/AsyncStorage) ni secrets (SecureStore).

## Méthode pas à pas
1. Ouvrir une seule connexion partagée (`SQLite.openDatabaseAsync`) et activer WAL pour lectures pendant écritures.
2. Versionner le schéma (`PRAGMA user_version`) ; chaque migration = fonction idempotente testée depuis chaque version publiée, jamais de DROP des données utilisateur.
3. Transactions pour les écritures liées (commande + lignes + outbox) : tout ou rien, surtout si Android tue l'app au milieu.
4. Index sur les colonnes filtrées/triées (statut, date, clé étrangère) ; vérifier avec EXPLAIN QUERY PLAN sur un volume réaliste (10k+ lignes).
5. Requêtes paramétrées uniquement ; jamais de concaténation de saisie utilisateur dans le SQL.
6. Synchro : colonnes `updated_at`, `deleted_at` (tombstones) et id client UUID pour fusionner sans doublons (voir offline-first).
7. Sauvegarde/restauration : export du fichier base pour support, chiffrement si données sensibles (SQLCipher selon besoin, complexité assumée).
8. Purge : rétention des anciennes lignes synchronisées pour ne pas saturer le stockage des petits téléphones.

## Exemple — Migration versionnée
```
const v = (await db.getFirstAsync('PRAGMA user_version')).user_version;
if (v < 2) { await db.execAsync('ALTER TABLE commandes ADD COLUMN repere TEXT');
  await db.execAsync('PRAGMA user_version = 2'); }
```

## Pièges fréquents
- Modifier le schéma sans migration : crash au lancement chez les utilisateurs existants, parfait chez les nouveaux.
- Charger 5 000 lignes en mémoire JS pour filtrer : SQL sait filtrer, le CPU faible non.
- Supprimer physiquement une ligne non synchronisée : le serveur la ressuscite à la synchro.

## Contexte Bénin / contraintes réelles
Bénin : catalogue et commandes consultables sans réseau dans une boutique ; prévoir la taille base sur stockage presque plein et un message clair si l'écriture échoue.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Migrations testées depuis chaque version publiée.
- [ ] Écritures critiques transactionnelles, prouvées par kill de l'app.
- [ ] Requêtes principales indexées et mesurées sur volume réel.
- [ ] Vérifié sur appareil Android réel d'entrée de gamme, pas seulement émulateur/simulateur.

## Vérification terrain avant de déclarer terminé
- [ ] Testé sur un Android d'entrée de gamme réel (2-3 Go RAM), batterie sous 30 % et mode économie d'énergie activé une fois.
- [ ] Testé en réseau dégradé : 3G bridée puis mode avion, avec reprise propre à la reconnexion.
- [ ] Testé app tuée par le système puis relancée : aucun état critique perdu, aucune action rejouée en double.
- [ ] Textes visibles en français simple, montants et dates au format local, aucun texte technique exposé à l'utilisateur.
- [ ] Aucun secret, token ou clé serveur dans le code de l'app ni dans le dépôt (audit rapide des fichiers modifiés).
- [ ] Comportement en échec décrit à l'utilisateur : ce qui s'est passé, ce qui est conservé, comment réessayer.
- [ ] Limites connues écrites dans le compte rendu : ce qui n'a pas pu être testé (iOS, opérateur, appareil) est nommé, pas caché.
- [ ] Mesure avant/après consignée quand il s'agit de performance, taille ou coût : chiffres, appareil, conditions.

## Livrable attendu
- Code ou configuration versionnée, relisible par une autre personne sans contexte oral.
- Compte rendu court : ce qui marche, sur quel appareil, avec quelles limites et quels coûts récurrents éventuels.
- Aucune promesse de gratuité illimitée : quotas EAS, frais stores et frais d'agrégateur de paiement sont rappelés quand ils s'appliquent.

## Décisions à trancher avant de coder
- Plateforme prioritaire : Android d'abord au Bénin ; iOS seulement si le public visé le justifie, avec son coût annuel associé.
- Niveau de service promis hors ligne et en réseau faible, écrit en une phrase testable avant l'implémentation.
- Données collectées : minimum nécessaire, durée de conservation, et qui y a accès côté serveur.
- Seuil de bascule : à quel volume (utilisateurs, builds, OTA) le plan gratuit EAS ne suffit plus, et qui paie alors.
- Plan de sortie : comment l'utilisateur récupère ses données et comment l'app reste maintenable sans son auteur initial.

## Sources à consulter (documentation publique officielle)
- Expo Docs : docs.expo.dev (guides EAS Build/Update/Submit, Expo Go, development builds, SDK reference).
- React Native Docs : reactnative.dev (performance, Hermes, nouvelle architecture Fabric/TurboModules).
- Vérifier versions et prix au moment de l'usage : SDK et tarifs EAS évoluent plusieurs fois par an.
