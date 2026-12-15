# FlashList — grandes listes fluides en React Native

Une liste de catalogue est l'écran qui vend : si elle saccade sur un Android faible, tout le reste est invisible.

## Quand l'utiliser
Use when: listes longues/catalogues/feeds lents, remplacer FlatList par FlashList, cellules, pagination. Not for: petites listes statiques ni grilles complexes déjà fluides.

## Méthode pas à pas
1. Mesurer d'abord : FPS et cellules vides pendant un scroll rapide sur appareil faible, pas sur simulateur.
2. `estimatedItemSize` réaliste (hauteur moyenne mesurée) ; des tailles très variables demandent des types de cellules séparés (`getItemType`).
3. Cellules pures et légères : `React.memo`, props stables, pas de fonction inline recréée par cellule, pas d'ombre portée coûteuse par item.
4. Images de cellule en taille exacte avec placeholder léger ; jamais l'image pleine résolution dans une vignette (voir expo-image).
5. Pagination : charger par pages (20-50), `onEndReachedThreshold` modéré, squelette discret, fin de liste explicite ; hors ligne = pages déjà en cache.
6. Clés stables = id métier, jamais l'index si la liste se réordonne.
7. Éviter les états globaux qui rerendent toute la liste à chaque frappe de recherche : débounce + sélecteurs fins.
8. Tester 500+ éléments, scroll aller-retour rapide, rotation, retour depuis un détail (position conservée).

## Exemple — Base FlashList
```
<FlashList data={produits} estimatedItemSize={96}
  keyExtractor={p => p.id} renderItem={renderProduit}
  onEndReached={pageSuivante} onEndReachedThreshold={0.5} />
```

## Pièges fréquents
- estimatedItemSize deviné faux : sauts de scroll et cellules vides.
- Cellule qui lance sa propre requête réseau : tempête de requêtes au scroll.
- Recherche qui rerend 1 000 cellules à chaque lettre.

## Contexte Bénin / contraintes réelles
Bénin : catalogues consultés en 3G sur 2 Go RAM — vignettes légères, pagination sobre, cache des pages vues pour re-consultation hors ligne.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Scroll rapide sans cellules vides sur appareil faible.
- [ ] Position et données conservées au retour d'un détail.
- [ ] Pagination sans doublons ni requêtes en tempête.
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
