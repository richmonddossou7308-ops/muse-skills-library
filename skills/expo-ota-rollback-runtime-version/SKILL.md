# EAS Update OTA — channels, runtimeVersion et rollback

Une OTA remplace le bundle JS et les assets, jamais le code natif. La discipline runtimeVersion évite d'envoyer du JS incompatible avec le binaire installé.

## Quand l'utiliser
Use when: publier un correctif JS/asset via EAS Update, gérer channels/branches, runtimeVersion, rollback d'une OTA défectueuse. Not for: changements natifs (nouveau binaire requis) ni build initial.

## Méthode pas à pas
1. Choisir une politique : `"runtimeVersion": {"policy": "appVersion"}` simple, ou fingerprint pour lier l'OTA à l'état natif exact.
2. Mapper channels = profils de build : production/preview/development ; un build production ne doit jamais recevoir le channel preview.
3. Publier : `eas update --channel production --message "fix panier"` après test sur le channel preview avec un build preview réel.
4. Vérifier la réception : tuer/relancer l'app deux fois (téléchargement puis application selon la config `updates.checkAutomatically`).
5. Rollback : republier le groupe précédent (`eas update:rollback` / republier l'update saine sur le channel) ; communiquer que les utilisateurs doivent rouvrir l'app.
6. Changement natif (nouveau module, permission, icône, SDK) : nouveau build + nouvelle runtimeVersion, OTA interdite pour ce contenu.
7. Surveiller les crashs post-OTA (Sentry) pendant 24 h ; une OTA sans monitoring est un déploiement aveugle.
8. Quota : Free = 1 000 utilisateurs actifs mensuels OTA (plafond dur), puis plans payants ; vérifier expo.dev/pricing, ne pas promettre l'illimité.

## Exemple — app.json (extrait)
```
"updates": {"url": "https://u.expo.dev/<project-id>"},
"runtimeVersion": {"policy": "appVersion"}
```

## Pièges fréquents
- OTA envoyée à un binaire trop ancien : crash au démarrage chez les utilisateurs qui n'ont pas mis à jour via le store.
- Tester l'OTA uniquement en Expo Go : Expo Go ne reçoit pas les updates de production.
- Corriger un bug natif par OTA : impossible, perte de temps pendant l'incident.

## Contexte Bénin / contraintes réelles
Faible bande passante : garder les bundles légers (images compressées, pas de grosses librairies JS), publier aux heures creuses, prévoir le message 'fermez et rouvrez l'app' en français simple pour les utilisateurs.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Correctif JS livré sans passage store, vérifié sur build réel.
- [ ] Rollback répété une fois avant le premier incident réel.
- [ ] Règle natif=build / JS=OTA écrite dans le README du projet.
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
