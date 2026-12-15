# Expo Go et QR code — workflow de développement

Expo Go est un bac à sable gratuit précompilé : le QR encode l'URL du serveur Metro, pas l'app elle-même. Il prouve l'UI/JS, jamais le binaire de production.

## Quand l'utiliser
Use when: démarrer/tester une app Expo sur téléphone réel via Expo Go et QR code, choisir LAN/tunnel, diagnostiquer un QR qui ne charge pas. Not for: modules natifs custom, push Android, validation release (development build requis).

## Méthode pas à pas
1. Vérifier versions : `npx expo --version`, SDK du projet = SDK supporté par l'Expo Go installé (un seul SDK par build Expo Go) ; mettre à jour l'un ou l'autre, jamais forcer.
2. Démarrer : `npx expo start` ; lire l'URL `exp://IP:8081` affichée, scanner le QR avec Expo Go (Android) ou l'appareil photo (iOS).
3. Même Wi-Fi obligatoire en LAN ; désactiver VPN/isolation AP du routeur si le téléphone ne joint pas l'IP du poste ; tester `exp://IP:8081` dans le navigateur du téléphone.
4. Réseau fermé ou testeur distant : `npx expo start --tunnel` (plus lent, dépend d'un relais) ; réserver au dépannage, pas au quotidien sur faible bande passante.
5. Cache Metro suspect : `npx expo start -c` ; erreur de bundle : lire la première erreur rouge, pas la cascade.
6. Basculer Expo Go / development build avec la touche `s` dans le terminal Metro quand les deux existent.
7. Sortir d'Expo Go dès qu'un module natif hors SDK, le push Android (retiré d'Expo Go depuis SDK 53), un scheme custom ou l'icône/splash réels comptent : passer en development build (`expo-dev-client`).
8. Partager un aperçu client : QR tunnel + date d'expiration annoncée ; ne jamais présenter Expo Go comme l'app finale ni son icône comme la vôtre.

## Exemple — Commandes de base
```
npx expo start            # LAN, QR dans le terminal
npx expo start --tunnel   # réseau fermé / testeur distant
npx expo start -c         # vider le cache Metro
# touche s : basculer Expo Go <-> development build
```

## Pièges fréquents
- QR scanné mais écran blanc : SDK mismatch ou bundle en erreur — vérifier les deux avant de réinstaller.
- Fonctionne au bureau, pas chez le client : isolation Wi-Fi ou IP différente ; le tunnel contourne, le LAN reste la référence.
- Push/OAuth/deep links 'marchent presque' dans Expo Go : comportement non représentatif, valider en development build.

## Contexte Bénin / contraintes réelles
Au Bénin : privilégier LAN (zéro data mobile), tunnel seulement si le Wi-Fi partagé isole les clients ; tester sur un Android d'entrée de gamme réel, pas seulement l'émulateur.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] App ouverte sur téléphone réel en <1 min depuis `npx expo start`.
- [ ] Cause d'un QR en échec identifiée (réseau/SDK/bundle) sans réinstallation aveugle.
- [ ] Point de bascule vers development build décidé et écrit.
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
