# GPS et géolocalisation Expo — premier plan et arrière-plan

La localisation coûte batterie, permissions sensibles et confiance : demander le minimum de précision et de durée que le service exige réellement.

## Quand l'utiliser
Use when: position ponctuelle, suivi livraison, géofencing, permissions localisation Android/iOS avec expo-location. Not for: cartographie complète ni navigation turn-by-turn.

## Méthode pas à pas
1. Choisir le niveau : position ponctuelle (premier plan) par défaut ; suivi continu seulement si le métier l'exige (livraison en cours).
2. Précision adaptée : `Accuracy.Balanced` pour 'près de moi', `High` seulement pour guidage ; `Highest` vide la batterie des petits téléphones.
3. Textes de permission app.json en français, spécifiques ('suivre votre livraison'), séparés premier plan / arrière-plan.
4. Arrière-plan Android : tâche définie via TaskManager + notification de service au premier plan visible ; iOS : mode background location + justification App Store solide.
5. Fréquence : distance minimale (ex. 25-50 m) plutôt qu'intervalle seul ; arrêter le suivi dès la fin de course, visiblement.
6. Positions périmées : afficher l'âge de la position, gérer GPS désactivé et mode avion (dernière position connue datée).
7. Vie privée : ne pas stocker l'historique complet si un point suffit ; rétention courte, accès restreint, mention dans la politique de confidentialité.
8. Tester : intérieur (GPS faible), rue dense, permission 'une seule fois' iOS, localisation approximative Android 12+.

## Exemple — Position ponctuelle sobre
```
const { status } = await Location.requestForegroundPermissionsAsync();
if (status !== 'granted') return repliManuel();
const pos = await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.Balanced });
```

## Pièges fréquents
- Demander l'arrière-plan dès l'inscription : refus et méfiance, stores tatillons.
- Suivi continu oublié après la livraison : batterie et données personnelles exposées.
- Faire semblant que la position est exacte à 5 m en intérieur.

## Contexte Bénin / contraintes réelles
Bénin : adresses souvent descriptives (quartier, repère) — combiner GPS + champ repère libre + téléphone du livreur ; ne jamais bloquer une commande faute de GPS.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Permission minimale obtenue sans friction, repli manuel toujours offert.
- [ ] Suivi arrêté de façon prouvée en fin de course.
- [ ] Âge et précision de la position honnêtement affichés.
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
