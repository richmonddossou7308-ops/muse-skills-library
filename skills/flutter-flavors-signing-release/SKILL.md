---
name: flutter-flavors-signing-release
description: >
  Use when preparing a Flutter release: dev/staging/prod flavors, Android keystore and Play App Signing, AAB build, obfuscation with split-debug-info, versionCode strategy, iOS signing basics. Not for store listing content or ASO (use store-listing-screenshots-and-assets).
---

# Flutter : flavors, signature et builds de release

## Flavors : séparer les environnements
Un flavor = un nom d'app, un identifiant, une config par environnement.
Sans flavors, un build de test finit par pointer sur la production.
1. Android : `productFlavors` dans `android/app/build.gradle` avec
   `applicationIdSuffix ".dev"` pour installer dev et prod côte à côte.
2. iOS : schemes + configurations Xcode correspondantes, bundle ID suffixé.
3. Dart : `--dart-define=ENV=prod` ou un fichier de config par flavor lu au
   démarrage ; ne jamais committer de secret dans un dart-define (il est
   extractible du binaire).
4. Lancer : `flutter run --flavor dev -t lib/main_dev.dart`.

## Signature Android : la clé qui ne se perd pas
1. Générer le keystore d'upload une fois, le sauvegarder hors du dépôt
   (gestionnaire de mots de passe + copie chiffrée) : le perdre bloque les
   mises à jour si Play App Signing n'est pas activé.
2. `key.properties` local, référencé dans Gradle, jamais commité ; en CI,
   secrets injectés par le fournisseur, jamais en clair dans le YAML.
3. Activer Play App Signing (défaut pour les nouvelles apps) : Google garde la
   clé finale, vous signez avec la clé d'upload, réinitialisable en cas de perte.
4. Vérifier l'empreinte SHA-1/SHA-256 de la clé Play (pas seulement locale)
   pour Firebase, Maps, et les liens d'app : c'est la source n°1 de
   « ça marche en debug, pas en production ».

## Build de release
```bash
flutter build appbundle --flavor prod --release   --obfuscate --split-debug-info=build/symbols/prod-1.4.0
```
- AAB obligatoire pour Google Play ; APK seulement pour distribution directe.
- `--split-debug-info` : archiver les symboles par version, sinon les crashs
  obfusqués sont illisibles (les téléverser dans Crashlytics/Sentry).
- Tester le build release signé en interne avant tout envoi : R8 peut
  supprimer du code utilisé par réflexion (JSON, plugins) sans erreur visible
  en debug.

## Versions
- `version: 1.4.0+27` dans pubspec : le `+27` est le versionCode Android /
  build iOS, strictement croissant à chaque envoi, jamais réutilisé.
- Stratégie simple : versionCode = numéro de build CI ou date AAMMJJNN ;
  l'écrire et s'y tenir, les stores refusent tout retour en arrière.
- Nom de version visible (1.4.0) : sémantique, orienté utilisateur.

## iOS en bref
- Compte Apple Developer : 99 $/an (Google Play : 25 $ une fois) — annoncer
  ces coûts avant de promettre une publication.
- Signature automatique Xcode pour commencer ; certificats/profils manuels
  seulement si la CI l'exige.
- Archive via `flutter build ipa --flavor prod`, envoi par Transporter ou CI.

## Checklist avant envoi
- Flavor prod confirmé : URL API, Firebase, nom et icône de production.
- versionCode supérieur au précédent, notes de version rédigées en français.
- Build interne installé sur un appareil réel, parcours critique testé.
- Symboles de débogage archivés avec le numéro de version.
- Aucun secret dans le dépôt ni dans les dart-define.

## CI et traçabilité
- Builder la release en CI depuis un tag git, jamais depuis un poste avec des
  modifications non commitées : le binaire publié doit être reproductible.
- Archiver avec chaque version : AAB/IPA, symboles, notes, et la liste des
  dart-define non secrets utilisés, pour pouvoir diagnostiquer après coup.
- Protéger la branche de release et les secrets de signature par revue
  obligatoire ; une clé d'upload compromise se révoque, un historique non.
