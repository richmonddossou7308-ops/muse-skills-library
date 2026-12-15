# Mobile Money Bénin en app Expo — SASPay / Flutterwave

Au Bénin, l'encaissement mobile passe par Mobile Money via un agrégateur (SASPay, Flutterwave selon éligibilité) ; l'app initie, le serveur confirme, le webhook fait foi — jamais l'écran de retour seul.

## Quand l'utiliser
Use when: encaisser en Mobile Money (MTN/Moov/Celtiis) depuis une app RN/Expo au Bénin via SASPay ou Flutterwave, webhooks, réconciliation. Not for: Stripe direct (non disponible au Bénin en direct) ni paiement par carte internationale seul.

## Méthode pas à pas
1. Vérifier l'éligibilité et les frais actuels de l'agrégateur pour le Bénin et les opérateurs visés avant de promettre un tarif ; écrire les frais dans le devis.
2. Flux : app -> serveur crée la session/transaction (montant calculé serveur) -> page/flux agrégateur (WebView navigateur système ou SDK) -> webhook serveur signé -> statut confirmé en base -> app relit le statut.
3. Ne jamais faire confiance au retour WebView/deep link pour marquer 'payé' : un retour peut être fermé, rejoué ou falsifié ; seul le webhook vérifié + interrogation serveur comptent.
4. Idempotence : référence transaction unique par commande, rejeu de webhook sans double crédit, états explicites (initié/en attente/confirmé/échoué/expiré).
5. Numéro Mobile Money : validation format béninois, confirmation visuelle du numéro avant débit, opérateur détecté mais corrigeable.
6. Échecs réels : solde insuffisant, timeout USSD, utilisateur qui abandonne — messages en français simple + bouton reprendre sans recréer un doublon.
7. Réconciliation quotidienne : rapport agrégateur vs commandes, écarts investigués ; reçu dans l'app + SMS/WhatsApp si possible.
8. Secrets agrégateur uniquement côté serveur ; l'app ne contient que des clés publiques quand l'agrégateur en prévoit.

## Exemple — Machine à états paiement
```
initie -> en_attente -> confirme (webhook verifie)
                     -> echoue / expire (jamais confirme par le retour app)
reference unique par commande, webhook idempotent
```

## Pièges fréquents
- Marquer payé au retour de la WebView : fraudes et commandes fantômes.
- Montant envoyé par l'app sans recalcul serveur : prix modifié par un client malveillant.
- Promettre Stripe au Bénin en direct : non disponible, prévoir SASPay/Flutterwave et le dire tôt.

## Contexte Bénin / contraintes réelles
Contexte : MTN, Moov et Celtiis Money dominent ; tester avec de vrais petits montants sur chaque opérateur visé, en 3G, app tuée pendant l'autorisation USSD.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Paiement confirmé uniquement par webhook vérifié, prouvé par test d'abandon.
- [ ] Aucun doublon après rejeu webhook ou reprise utilisateur.
- [ ] Réconciliation quotidienne possible depuis les rapports.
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
