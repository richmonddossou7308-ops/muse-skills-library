# SecureStore, biométrie et session mobile Expo

Le téléphone est partagé, perdu, revendu : les secrets vivent dans le coffre système (Keychain/Keystore), la biométrie déverrouille localement, le serveur reste juge.

## Quand l'utiliser
Use when: stocker tokens, déverrouillage biométrique (expo-local-authentication), session et refresh token en mobile. Not for: stocker de gros volumes ni remplacer l'auth serveur.

## Méthode pas à pas
1. Tokens dans `expo-secure-store` (Keychain iOS / Keystore Android), jamais AsyncStorage en clair pour un refresh token.
2. Limite SecureStore ~2 Ko par valeur sur certaines plateformes : stocker le token, pas le profil entier.
3. Biométrie : vérifier disponibilité + enrôlement (`hasHardwareAsync`, `isEnrolledAsync`), repli code PIN app, jamais bloquer définitivement un utilisateur légitime.
4. La biométrie ne remplace pas le mot de passe serveur : elle déverrouille la session locale ; les actions sensibles (paiement, changement de numéro) redemandent une preuve fraîche.
5. Refresh token rotatif côté serveur, révocation à la déconnexion et au changement d'appareil ; access token court (minutes).
6. Verrouillage auto après inactivité configurable ; masquer le contenu dans l'aperçu multitâche si données sensibles.
7. Déconnexion = effacer SecureStore + caches sensibles + désassocier le token push.
8. Tester : empreinte non enrôlée, visage échoué 3 fois, changement d'empreintes du téléphone, restauration sur nouvel appareil.

## Exemple — Lecture protégée
```
const token = await SecureStore.getItemAsync('refresh_token',
  { requireAuthentication: true }); // biométrie/PIN système
```

## Pièges fréquents
- Token en AsyncStorage : lisible sur appareil rooté ou sauvegarde extraite.
- Biométrie comme seule barrière avant un virement : un doigt endormi suffit.
- Session éternelle sans révocation : téléphone vendu = compte offert.

## Contexte Bénin / contraintes réelles
Bénin : téléphones partagés en famille/boutique fréquents — profils séparés ou verrouillage rapide valent plus qu'une biométrie absente sur l'entrée de gamme.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Aucun secret hors SecureStore (audit du code).
- [ ] Repli PIN fonctionnel, aucun blocage définitif.
- [ ] Déconnexion qui efface réellement session et push.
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
