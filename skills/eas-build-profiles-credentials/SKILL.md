# EAS Build — profils, credentials et coûts honnêtes

EAS Build compile et signe dans le cloud : utile sans Mac pour iOS et pour des binaires reproductibles. Le SDK Expo reste gratuit (MIT) ; seuls les services cloud sont facturés.

## Quand l'utiliser
Use when: configurer eas.json (development/preview/production), credentials Android/iOS, builds cloud vs locaux, estimer le coût EAS. Not for: soumission store détaillée (eas-app-stores) ni OTA (expo-ota-rollback-runtime-version).

## Méthode pas à pas
1. `eas build:configure` crée eas.json ; définir trois profils : development (dev client, distribution internal), preview (APK installable direct), production (AAB/IPA store).
2. Android preview : `"android": {"buildType": "apk"}` pour partage direct ; production : AAB par défaut pour Play (livraison fractionnée par appareil).
3. Credentials : laisser EAS gérer keystore Android au premier build, puis sauvegarder une copie hors ligne — perdre le keystore = ne plus pouvoir mettre à jour l'app Play sous la même identité (sauf Play App Signing).
4. iOS : compte Apple Developer 99 $/an requis pour TestFlight/App Store ; sans lui, build simulateur ou installation locale seulement. Google Play : 25 $ unique.
5. Variables d'environnement par profil dans eas.json (`env`) ou EAS Secrets ; jamais de secret en dur dans le dépôt.
6. Build local gratuit quand possible : `eas build --local` (Android sur Linux/Windows, iOS exige macOS/Xcode) pour économiser le quota cloud.
7. Lire les logs par phase (install, prebuild, gradle/xcode) : corriger la première phase en échec, ne pas relancer à l'aveugle (quota).
8. Versionner : `appVersionSource: remote` + autoIncrement sur production pour éviter les refus Play 'versionCode déjà utilisé'.

## Exemple — eas.json minimal
```
{
  "build": {
    "development": {"developmentClient": true, "distribution": "internal"},
    "preview": {"distribution": "internal", "android": {"buildType": "apk"}},
    "production": {"autoIncrement": true}
  }
}
```

## Pièges fréquents
- Lancer 5 builds production pour un bug JS : un development build + OTA aurait suffi ; chaque build cloud consomme le quota.
- Keystore régénéré sans réfléchir : signatures incompatibles, utilisateurs bloqués sur l'ancienne version.
- Confondre APK preview (partage direct) et AAB production (Play uniquement, non installable tel quel).

## Contexte Bénin / contraintes réelles
Coûts honnêtes (vérifier expo.dev/pricing avant de promettre) : Free = 15 builds Android + 15 iOS/mois, file basse priorité (90+ min en pointe), timeout 45 min ; Starter 19 $/mois + usage, Production 199 $/mois + usage. Au Bénin, Android d'abord : le gratuit suffit souvent si on build localement et qu'on réserve le cloud aux releases.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Trois profils fonctionnels, preview APK installée sur un vrai téléphone.
- [ ] Keystore sauvegardé hors ligne, emplacement connu.
- [ ] Coût mensuel estimé écrit avant tout engagement payant.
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
