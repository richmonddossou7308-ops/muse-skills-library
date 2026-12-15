---
name: flutter-fcm-push-notifications
description: >
  Use when adding Firebase Cloud Messaging push to a Flutter app: firebase_messaging setup, Android 13+ POST_NOTIFICATIONS permission, APNs on iOS, foreground/background/terminated handling, data vs notification messages, token lifecycle. Not for web push (use web-push-vapid-notifications) or Capacitor apps.
---

# Notifications push Flutter avec FCM

## Modèle mental
FCM livre des messages ; l'app décide de l'affichage selon son état. Trois
états, trois chemins de code différents — les tester tous les trois :
premier plan, arrière-plan, et app tuée (terminated).

## Mise en place
1. `flutterfire configure` génère `firebase_options.dart` et les fichiers
   natifs ; ne jamais éditer `google-services.json` à la main.
2. Paquets : `firebase_core`, `firebase_messaging`, et
   `flutter_local_notifications` pour afficher en premier plan.
3. Android 13+ : permission `POST_NOTIFICATIONS` à demander en contexte
   (après une action qui justifie les notifications), pas au premier lancement.
4. iOS : capacité Push Notifications + Background Modes (remote notifications),
   clé APNs (.p8) téléversée dans la console Firebase ; sans elle, aucun push iOS.
   Compte Apple Developer requis : 99 $/an, à annoncer honnêtement.

## Les trois états
```dart
// Premier plan : FCM n'affiche RIEN automatiquement -> afficher soi-même
FirebaseMessaging.onMessage.listen((m) => showLocalNotification(m));
// Arrière-plan, app vivante : tap sur la notification
FirebaseMessaging.onMessageOpenedApp.listen((m) => navigate(m.data));
// App tuée : message qui a lancé l'app
final initial = await FirebaseMessaging.instance.getInitialMessage();
```
Le handler arrière-plan doit être une fonction top-level annotée
`@pragma('vm:entry-point')`, enregistrée avant `runApp`, sans accès à l'UI.

## Notification vs data message
- Message « notification » : affiché par le système en arrière-plan, simple,
  mais contrôle limité (pas de boutons riches, délai possible).
- Message « data » : l'app construit l'affichage ; priorité haute requise pour
  réveiller l'app, et Android peut le différer si l'app est en veille profonde.
- Règle : contenu visible simple = notification ; logique métier (sync
  silencieuse, badge, deep link complexe) = data + affichage local.

## Jetons : cycle de vie
1. Récupérer le token après permission, l'envoyer au serveur lié à l'utilisateur.
2. Écouter `onTokenRefresh` : un token périmé = notifications perdues en silence.
3. Au logout, dissocier le token côté serveur, sinon l'ancien utilisateur
   reçoit les notifications du nouveau sur le même téléphone partagé.
4. Nettoyer côté serveur les tokens rejetés (`registration-token-not-registered`).

## Deep links et charge utile
- Mettre une route stable dans `data` (`route: /commande/123`), jamais de texte
  libre à parser ; valider la route avant navigation (lien expiré, autre compte).
- Ne jamais mettre de donnée sensible dans le payload : il transite par Google
  et s'affiche sur écran verrouillé. « Vous avez une réponse » suffit.

## Pièges spécifiques
- Constructeurs agressifs (Tecno/Infinix/Xiaomi) : l'app tuée par l'économiseur
  de batterie ne reçoit pas les data messages ; guider l'utilisateur vers
  l'autorisation d'arrière-plan si les notifications sont critiques.
- Canal Android : créer le canal avec l'importance voulue dès le départ ;
  l'importance d'un canal existant ne peut plus être augmentée par l'app.
- iOS ne livre pas les pushes en simulateur de façon fiable : tester sur
  appareil réel avec un build TestFlight ou ad hoc.
- Ne pas spammer : chaque push non pertinent augmente les désactivations et
  les désinstallations ; regrouper, respecter les heures locales.

## Critères de validation
- Push reçu et tapé dans les 3 états, navigation correcte à chaque fois.
- Refus de permission géré sans boucle de redemande.
- Token rafraîchi et logout testés ; aucun push vers l'ancien compte.
- Test sur un Tecno/Infinix réel, app fermée depuis les récentes.
