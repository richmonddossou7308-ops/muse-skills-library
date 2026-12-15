# Images et médias Expo — expo-image, cache et bande passante

Chaque image non optimisée se paie trois fois : data de l'utilisateur, RAM du téléphone, temps d'attente avant l'achat.

## Quand l'utiliser
Use when: afficher/cacher des images avec expo-image, placeholders, formats, redimensionnement serveur, économie de data. Not for: édition photo avancée ni vidéo longue.

## Méthode pas à pas
1. Utiliser `expo-image` : cache disque/mémoire, décodage efficace, `contentFit`, transition douce sans coût JS par frame.
2. Servir la bonne taille : variantes serveur (vignette 400, détail 1080) via CDN/paramètres d'image ; jamais l'original 4000px pour une carte produit.
3. Formats modernes quand supportés (WebP/AVIF selon plateforme) avec repli JPEG ; qualité ~70-80 pour photos produits.
4. Placeholder : blurhash/thumbhash ou fond couleur de marque ; l'écran ne doit jamais sauter quand l'image arrive (dimensions réservées).
5. Politique de cache : `cachePolicy='memory-disk'` pour catalogue, purge bornée ; données sensibles jamais en cache partagé.
6. Précharger seulement l'écran suivant probable, pas tout le catalogue sur data mobile ; respecter le mode économie de données si détectable.
7. Uploads utilisateur : redimensionner/compresser avant envoi, file offline, progression visible, reprise.
8. Mesurer : poids total de l'écran principal en Ko, temps d'affichage des images en 3G bridée.

## Exemple — Image sobre
```
<Image source={{ uri: produit.image400 }} style={{ width: '100%', aspectRatio: 1 }}
  contentFit='cover' placeholder={{ blurhash: produit.blurhash }}
  cachePolicy='memory-disk' transition={200} />
```

## Pièges fréquents
- Grille de 50 images pleine résolution : RAM saturée, app tuée.
- Pas de dimensions réservées : le bouton d'achat bouge sous le doigt.
- Cache infini qui remplit un stockage déjà plein.

## Contexte Bénin / contraintes réelles
Bénin : la data se paie au Mo — afficher des vignettes légères, charger le détail à la demande, et laisser l'utilisateur choisir 'qualité réduite' sur réseau mobile.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Écran principal < ~500 Ko d'images mesurés.
- [ ] Aucun saut de mise en page à l'arrivée des images.
- [ ] Re-consultation hors ligne des images déjà vues.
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
