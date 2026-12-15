# Deep linking Expo — scheme, universal links, app links

Un lien partagé sur WhatsApp doit ouvrir le bon produit dans l'app si elle est installée, et une page web utile sinon — jamais une erreur.

## Quand l'utiliser
Use when: liens qui ouvrent un écran précis (partage produit, notification, retour paiement), scheme custom, Universal Links iOS / App Links Android. Not for: navigation interne simple (expo-router suffit).

## Méthode pas à pas
1. Définir le scheme dans app.json (`scheme: 'monapp'`) pour les liens internes/notifications ; tester `npx uri-scheme open monapp://produit/123 --android`.
2. Liens web vérifiés : Universal Links iOS (apple-app-site-association sur le domaine, entitlement associatedDomains) et App Links Android (assetlinks.json, intentFilters autoVerify).
3. Avec Expo Router, les routes fichier deviennent les cibles : `/produit/[id]` répond à `monapp://produit/123` et au lien https équivalent.
4. Repli web : la même URL https sert une page produit avec bouton d'installation ; pas de page blanche pour les non-installés.
5. Paramètres validés : id inconnu, lien expiré, utilisateur non connecté (connexion puis reprise vers la cible, pas perte du lien).
6. Retour paiement/OAuth : scheme dédié, vérification serveur du résultat, jamais de confiance au seul paramètre de retour.
7. Ne pas tester les liens vérifiés dans Expo Go (scheme d'Expo Go, pas le vôtre) : development/production build requis.
8. Tester depuis WhatsApp, SMS, navigateur, app tuée et app en arrière-plan, sur Android faible.

## Exemple — app.json (extrait)
```
"scheme": "monapp",
"ios": {"associatedDomains": ["applinks:exemple.bj"]},
"android": {"intentFilters": [{"action": "VIEW", "autoVerify": true,
  "data": [{"scheme": "https", "host": "exemple.bj", "pathPrefix": "/produit"}],
  "category": ["BROWSABLE", "DEFAULT"]}]}
```

## Pièges fréquents
- assetlinks.json avec mauvaise empreinte SHA-256 : Android ouvre le navigateur, silencieusement.
- Lien qui exige la connexion puis jette la cible : l'utilisateur partagé abandonne.
- Valider en Expo Go puis découvrir en production que rien n'est vérifié.

## Contexte Bénin / contraintes réelles
Bénin : le partage WhatsApp est le canal d'acquisition principal ; chaque lien produit/promo doit survivre au transfert, à l'app tuée et à l'absence de l'app.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Lien https ouvre le bon écran app installée, page web utile sinon.
- [ ] Cible conservée après connexion forcée.
- [ ] Tests WhatsApp/app tuée réussis sur Android réel.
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
