# Taille d'app Android — AAB, splits et budget Mo

Sur data payée au Mo et stockage plein, la taille de téléchargement décide de l'installation autant que la fonctionnalité.

## Quand l'utiliser
Use when: réduire la taille téléchargée d'une app RN/Expo, AAB vs APK, ressources, librairies natives, analyse du bundle. Not for: optimisation runtime (voir android-go-low-ram).

## Méthode pas à pas
1. Livrer en AAB sur Play : livraison fractionnée (ABI, densité, langue) = chaque téléphone ne télécharge que sa part ; l'APK universel reste pour partage direct, plus lourd.
2. Analyser avant de couper : `bundletool`/analyseur APK, taille par librairie native (.so par ABI), assets, bundle JS/Hermes bytecode.
3. ABI : arm64-v8a + armeabi-v7a couvrent l'essentiel du parc béninois ; x86 seulement si émulateurs visés.
4. Assets : images compressées aux tailles d'usage, polices subset (latin + accents français), sons courts compressés ; supprimer les assets d'écrans morts.
5. Dépendances : chaque module natif ajoute des .so ; auditer les librairies doublons (deux moteurs d'image, deux cartes) avant d'ajouter.
6. R8/ProGuard Android activé en release, shrinkResources ; vérifier qu'aucune classe réflexive nécessaire n'est supprimée (tests release réels).
7. Différer le lourd : modules de fonctionnalité à la demande ou contenu téléchargé en Wi-Fi plutôt qu'embarqué.
8. Budget écrit et suivi à chaque release : taille AAB téléchargée sur appareil type, pas seulement taille du fichier produit.

## Exemple — Budget à suivre
```
AAB telecharge (arm64, fr, xxhdpi) : viser < 30 Mo
APK universel partage direct : annoncer sa taille reelle
Chaque +5 Mo = justification ecrite dans la release
```

## Pièges fréquents
- Annoncer la taille de l'AAB comme taille téléchargée : trompeur dans les deux sens.
- Embarquer des vidéos de démo dans l'app au lieu de les streamer/télécharger en Wi-Fi.
- Activer R8 sans tester la release : crashs seulement chez les utilisateurs.

## Contexte Bénin / contraintes réelles
Bénin : partage d'APK de téléphone à téléphone fréquent hors Play — un APK raisonnable et une page de téléchargement honnête sur la taille aident l'adoption.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Taille téléchargée mesurée par type d'appareil, budget respecté.
- [ ] Aucune librairie native doublon sans justification.
- [ ] Release R8 testée sur appareil réel avant publication.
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
