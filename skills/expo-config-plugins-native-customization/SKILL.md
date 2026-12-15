# Config plugins Expo — personnalisation native sans éjecter

Le config plugin est la façon durable de personnaliser le natif en workflow managé : la modification survit aux prebuilds, l'édition manuelle de android/ non.

## Quand l'utiliser
Use when: modifier AndroidManifest/Info.plist/Gradle via config plugins, permissions, schemes, éviter l'éjection manuelle. Not for: écrire un module natif complet (expo-module déjà présente).

## Méthode pas à pas
1. Préférer d'abord les champs app.json et les plugins officiels des librairies ; n'écrire un plugin custom que pour le reste.
2. Un plugin = fonction qui reçoit la config et la modifie via les mods (`withAndroidManifest`, `withInfoPlist`, `withGradleProperties`) ; idempotent : relancé, il ne duplique rien.
3. Permissions : ajouter seulement le nécessaire, retirer celles héritées des librairies mais inutilisées (`blockedPermissions` Android) — les stores et les utilisateurs regardent.
4. Tester par `npx expo prebuild --clean` puis inspecter le diff natif généré ; commiter le plugin et app.json, pas les dossiers android/ios régénérables (sauf choix assumé).
5. Props de plugin typées et documentées dans le README ; valeurs par environnement via app.config.js plutôt qu'en dur.
6. Attention aux upgrades SDK : un plugin qui patche du texte Gradle peut casser silencieusement — test de prebuild dans la CI à chaque montée de SDK.
7. Ne jamais patcher node_modules à la main sans patch-package versionné ; préférer plugin ou fork assumé.
8. Vérifier le résultat dans le binaire : permission absente, scheme présent, métadonnée correcte, sur build preview réel.

## Exemple — Squelette de plugin
```
const { withAndroidManifest } = require('@expo/config-plugins');
module.exports = (config) => withAndroidManifest(config, (c) => {
  // modifier c.modResults de facon idempotente
  return c;
});
```

## Pièges fréquents
- Éditer android/ à la main en workflow managé : tout disparaît au prochain prebuild.
- Plugin non idempotent : entrées dupliquées à chaque build, manifest invalide.
- Permissions héritées jamais auditées : refus store ou méfiance utilisateur.

## Contexte Bénin / contraintes réelles
Bénin : builds souvent relancés après des mois par une autre personne — plugin documenté en français et prebuild reproductible valent mieux qu'un dossier android/ mystérieux.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Prebuild propre reproductible depuis un clone frais.
- [ ] Diff natif inspecté et conforme à l'intention.
- [ ] Permissions finales auditées dans le binaire livré.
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
