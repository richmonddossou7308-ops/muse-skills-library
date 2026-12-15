# Accessibilité mobile RN — lecteurs d'écran et français clair

L'accessibilité mobile, c'est d'abord des libellés qui disent l'action, des cibles qu'on peut toucher, et un ordre de lecture qui suit le sens.

## Quand l'utiliser
Use when: rendre une app RN/Expo utilisable avec TalkBack/VoiceOver, cibles tactiles, contrastes, textes français simples. Not for: audit WCAG web complet (a11y-audit).

## Méthode pas à pas
1. Chaque élément interactif : `accessibilityRole` (button/link/checkbox), `accessibilityLabel` en français d'action ('Ajouter le pain au panier'), état (`accessibilityState` selected/disabled).
2. Cibles tactiles >= 48dp Android / 44pt iOS, espacées ; les petites icônes reçoivent un hitSlop généreux.
3. Ordre de lecture = ordre visuel ; regrouper les cartes (`accessible` sur le conteneur) pour éviter dix arrêts par produit.
4. Contrastes texte >= 4.5:1, jamais l'information par la seule couleur (statut = icône + texte).
5. Police système respectée (allowFontScaling) sans casse à 130-200 % ; tester les écrans critiques en grande police.
6. Mouvement réduit : respecter le réglage système, couper les animations décoratives longues.
7. Formulaires : libellés associés, erreurs annoncées et écrites près du champ, pas seulement en rouge.
8. Tester avec TalkBack sur Android faible réel, parcours achat complet les yeux fermés, puis VoiceOver si iOS visé.

## Exemple — Bouton accessible
```
<Pressable accessibilityRole='button'
  accessibilityLabel='Ajouter le pain au panier'
  accessibilityState={{ disabled: rupture }} hitSlop={8}>
```

## Pièges fréquents
- Icône sans libellé : TalkBack annonce 'bouton' sans dire lequel.
- Texte gris clair sur blanc illisible en plein soleil, même sans handicap.
- Désactiver le scaling de police 'pour le design' : exclut les malvoyants et les seniors.

## Contexte Bénin / contraintes réelles
Bénin : plein soleil, écrans médiocres, utilisateurs peu alphabétisés — gros boutons, français simple, icônes + texte, confirmation orale/visuelle claire des montants.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Parcours principal faisable au TalkBack seul.
- [ ] Aucune cible critique < 48dp, contrastes vérifiés.
- [ ] Grande police système sans débordement critique.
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
