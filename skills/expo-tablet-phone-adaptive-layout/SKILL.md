# Layouts adaptatifs téléphone/tablette en Expo

Adapter ne veut pas dire étirer : sur tablette, l'espace gagné sert la lecture et la navigation, pas des boutons géants.

## Quand l'utiliser
Use when: une app RN/Expo doit bien vivre sur petit téléphone, grand téléphone, tablette et pliable : breakpoints, master-detail, orientation. Not for: design mobile de base déjà couvert (mobile-design).

## Méthode pas à pas
1. Définir des breakpoints par largeur utile (ex. <600 compact, 600-1024 moyen, >1024 large) via `useWindowDimensions`, jamais par modèle d'appareil.
2. Compact : une colonne, navigation basse ; moyen/large : master-detail (liste + détail côte à côte), rail de navigation latéral.
3. Zones sûres partout : encoche, barre de gestes, coins arrondis (`react-native-safe-area-context`), surtout en paysage.
4. Texte qui respire : largeur de lecture maximale (~640) centrée sur grand écran, tailles de police qui respectent le réglage système.
5. Grilles : colonnes calculées depuis la largeur (cartes min ~160), pas un nombre fixe qui casse sur petit écran.
6. Orientation : décider par écran (vidéo/carte en paysage, formulaires en portrait verrouillé si métier) et tester la rotation sans perte d'état.
7. Cadres de présentation : captures store téléphone + tablette séparées, jamais une capture téléphone étirée.
8. Tester : petit Android 720p, tablette 10", pliable ouvert/fermé, police système à 130 %.

## Exemple — Breakpoint simple
```
const { width } = useWindowDimensions();
const large = width >= 900;
return large ? <MasterDetail/> : <PileNavigation/>;
```

## Pièges fréquents
- Tablette = téléphone zoomé : lignes de texte interminables, cibles énormes.
- État perdu à la rotation : formulaire effacé en tournant la tablette.
- Ignorer les zones sûres en paysage : bouton sous l'encoche.

## Contexte Bénin / contraintes réelles
Bénin : tablettes en boutique/école/bureau partagées, téléphones personnels petits — le même compte doit rester lisible et utilisable sur les deux.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Aucun débordement aux trois breakpoints testés.
- [ ] Master-detail réel sur large, pas un étirement.
- [ ] Rotation et police 130 % sans perte ni casse.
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
