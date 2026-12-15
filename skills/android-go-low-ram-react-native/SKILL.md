# React Native sur Android entrée de gamme / faible RAM

Le téléphone de référence n'est pas le flagship du développeur : c'est un Android 2 Go RAM, écran 720p, stockage quasi plein, réseau 3G instable.

## Quand l'utiliser
Use when: optimiser une app RN/Expo pour Android Go et téléphones 1-3 Go RAM dominants au Bénin : démarrage, mémoire, jank. Not for: optimisation iOS haut de gamme ni micro-benchmarks synthétiques.

## Méthode pas à pas
1. Mesurer d'abord sur l'appareil réel le plus faible disponible : temps jusqu'à premier écran utile, RAM (Android Studio Profiler / `adb shell dumpsys meminfo`), FPS des listes.
2. Hermes activé (défaut RN récent) : bytecode précompilé, démarrage plus rapide, mémoire moindre que JSC ; vérifier qu'aucune lib ne force JSC.
3. Différer le non-critique : charger écrans secondaires en lazy (`React.lazy`/imports dynamiques), reporter analytics et préchargements après le premier rendu interactif.
4. Images : tailles exactes d'affichage, formats compressés, cache borné ; une photo 4000px dans une liste tue la RAM (voir expo-image-media-optimization).
5. Listes longues : FlashList, cellules légères, pas d'ombres/transparences coûteuses par cellule (voir react-native-flashlist-large-lists).
6. Animations sur le thread UI (Reanimated worklets / `useNativeDriver`) ; jamais d'animation JS par frame sur un CPU faible.
7. Réduire le bundle JS : auditer les dépendances lourdes (moment, lodash entier), tree-shaking, supprimer les écrans morts.
8. Tester en conditions réelles : mode économie d'énergie, 3G bridée, stockage à 95 %, app tuée puis relancée depuis un lien.

## Exemple — Budget de performance à écrire
```
Démarrage à froid -> écran utile : < 3 s sur 2 Go RAM
RAM au repos écran principal : < 250 Mo
Liste 100 éléments : scroll sans saccade visible
APK/AAB téléchargé : viser < 30 Mo
```

## Pièges fréquents
- Optimiser sur émulateur rapide puis découvrir le jank chez les clients.
- Garder toutes les données en mémoire 'au cas où' : Android tue le processus, l'utilisateur perd son formulaire.
- Splash screen long qui masque un démarrage lent au lieu de le corriger.

## Contexte Bénin / contraintes réelles
Contexte Bénin : Android dominant, appareils Tecno/Infinix/Itel fréquents, data chère — chaque Mo de bundle et chaque seconde de démarrage comptent commercialement.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Budgets chiffrés mesurés sur appareil faible réel, avant/après.
- [ ] Aucune régression RAM sur l'écran principal après ajout de fonctionnalité.
- [ ] App utilisable en 3G bridée et mode économie d'énergie.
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
