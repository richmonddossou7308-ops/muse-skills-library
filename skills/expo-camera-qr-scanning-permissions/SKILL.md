# Caméra et scan QR/barcode avec Expo

Le scan doit réussir vite sur un capteur médiocre, en pleine lumière ou dans un magasin sombre, et échouer proprement si la permission est refusée.

## Quand l'utiliser
Use when: scanner QR codes/codes-barres, prendre des photos, gérer permissions caméra/micro dans Expo (expo-camera). Not for: vision par ordinateur temps réel avancée (react-native-vision-camera déjà présente).

## Méthode pas à pas
1. Installer `expo-camera`, déclarer les textes de permission dans app.json (plugin) en français clair : pourquoi la caméra, pas un texte générique.
2. Demander la permission au moment de l'action (bouton 'Scanner'), pas au lancement ; expliquer avant la boîte système si le contexte n'est pas évident.
3. Permission refusée définitivement : écran de repli avec saisie manuelle du code + bouton vers les réglages (`Linking.openSettings()`), jamais un cul-de-sac.
4. Limiter les types scannés (`barcodeScannerSettings.barcodeTypes: ['qr']`) : moins de faux positifs, décodage plus rapide sur CPU faible.
5. Anti-doublon : verrouiller après le premier scan valide, vibration/son discret, traiter puis réarmer explicitement.
6. Valider le contenu scanné (préfixe, signature, domaine) avant toute action : un QR collé par un tiers ne doit pas déclencher un paiement ou ouvrir n'importe quelle URL.
7. Photo produit : compresser/redimensionner avant upload (largeur max ~1280, qualité ~0.7), file d'envoi offline si réseau faible.
8. Tester : QR froissé, écran d'un autre téléphone, faible lumière, caméra frontale, permission refusée puis accordée via réglages.

## Exemple — Réglage scan ciblé
```
<CameraView barcodeScannerSettings={{ barcodeTypes: ['qr'] }}
  onBarcodeScanned={verrou ? undefined : traiterScan} />
```

## Pièges fréquents
- Scanner en continu sans verrou : la même commande traitée dix fois.
- Faire confiance au QR : redirection paiement vers un compte frauduleux.
- Permission demandée au premier lancement sans contexte : refus massif et définitif.

## Contexte Bénin / contraintes réelles
Usages Bénin : paiement/retrait en boutique, billetterie, inventaire ; prévoir toujours la saisie manuelle du code, les caméras d'entrée de gamme peinent sur les petits QR imprimés.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Scan valide en <2 s en conditions réelles variées.
- [ ] Refus de permission = repli manuel fonctionnel.
- [ ] Contenu QR validé avant action sensible, doublons impossibles.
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
