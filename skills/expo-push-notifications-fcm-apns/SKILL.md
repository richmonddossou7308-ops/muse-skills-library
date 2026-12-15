# Push notifications Expo — FCM, APNs et tokens

Un push réussi = bon token, bon canal, bon moment, et un tap qui ouvre le bon écran — pas seulement un envoi serveur en 200.

## Quand l'utiliser
Use when: notifications push distantes/locales avec expo-notifications, tokens, canaux Android, deep link depuis notification. Not for: rédaction marketing des messages (push-notification-writer) ni Expo Go Android (push retiré, development build requis).

## Méthode pas à pas
1. Development build obligatoire pour tester le push Android (retiré d'Expo Go depuis SDK 53) ; iOS exige un appareil réel et le compte Apple Developer 99 $/an pour APNs production.
2. Configurer les credentials : FCM (google-services.json / clé serveur via EAS credentials), APNs key via EAS ; vérifier l'environnement sandbox vs production.
3. Canaux Android créés avant tout envoi (commandes, promos, rappels) avec importance adaptée ; l'utilisateur peut couper les promos sans perdre les commandes.
4. Token : récupérer l'ExpoPushToken, l'associer au compte côté serveur, gérer rotation/désinstallation (receipts, DeviceNotRegistered = purger).
5. Payload minimal : titre, corps, `data: {screen, id}` ; le tap navigue via le routeur, y compris app tuée (réponse initiale de notification).
6. Permissions : demander après un premier succès utilisateur, pas au lancement ; refus = rappels locaux ou SMS/WhatsApp selon le métier, sans harceler.
7. Envoi serveur par lots, receipts vérifiés, taux d'échec surveillé ; jamais de secret serveur dans l'app.
8. Tester : app au premier plan, arrière-plan, tuée, mode ne pas déranger, token après réinstallation.

## Exemple — Canal Android + handler
```
await Notifications.setNotificationChannelAsync('commandes', {
  name: 'Commandes', importance: Notifications.AndroidImportance.HIGH });
Notifications.addNotificationResponseReceivedListener(r =>
  router.push(r.notification.request.content.data.url));
```

## Pièges fréquents
- Tester le push dans Expo Go Android et conclure que 'ça ne marche pas'.
- Un seul canal pour tout : l'utilisateur coupe tout, y compris les alertes critiques.
- Tap qui ouvre l'accueil au lieu de la commande concernée.

## Contexte Bénin / contraintes réelles
Bénin : data intermittente = push retardés ; pour l'urgent (paiement, livraison), prévoir repli SMS/WhatsApp et ne jamais faire dépendre une confirmation d'argent du seul push.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Push reçu et tapé vers le bon écran dans les trois états de l'app.
- [ ] Tokens morts purgés via receipts.
- [ ] Canaux séparés, opt-out promo sans perdre l'essentiel.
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
