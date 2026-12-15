# Offline-first et faible bande passante en React Native

Hors ligne n'est pas un état d'erreur : c'est un mode normal. L'app lit localement, écrit localement, synchronise quand elle peut, et dit honnêtement ce qui est en attente.

## Quand l'utiliser
Use when: concevoir une app RN/Expo qui fonctionne hors ligne, synchronise à la reconnexion, tolère 2G/3G et coupures. Not for: streaming temps réel ni jeux en ligne.

## Méthode pas à pas
1. Classer les données : lecture seule (catalogue, cache long), écritures utilisateur (commandes, formulaires = file d'attente), temps réel (statut paiement = jamais inventé hors ligne).
2. Stockage local : SQLite pour structuré/requêtable, MMKV/AsyncStorage pour préférences ; chiffrer le sensible (voir expo-secure-store-biometrics-auth).
3. File d'outbox : chaque écriture = enregistrement local avec id client UUID + statut (pending/sent/failed), envoi idempotent côté serveur (le même UUID rejoué ne crée pas de doublon).
4. Détection réseau : NetInfo pour l'état, mais toujours gérer l'échec de requête — 'connecté' ne veut pas dire 'serveur joignable'.
5. Reprises : backoff exponentiel avec jitter, envoi par lots, reprise au retour au premier plan ; jamais de boucle de retry qui vide la batterie/data.
6. Conflits : dernière écriture gagne seulement si le métier l'accepte ; sinon version serveur + écran de résolution simple en français.
7. Médias : télécharger en Wi-Fi de préférence, vignettes d'abord, plein format à la demande ; afficher la taille avant un gros téléchargement sur data mobile.
8. UX honnête : badge 'en attente d'envoi', dernière synchro affichée, bouton 'Réessayer' ; ne jamais afficher 'envoyé' avant confirmation serveur.

## Exemple — Modèle d'outbox
```
outbox(id UUID, type, payload JSON, statut, essais, cree_le)
-- envoi : POST avec Idempotency-Key = id
-- succès serveur -> statut=sent ; échec -> essais+1, backoff
```

## Pièges fréquents
- Cache sans date d'expiration : prix/promos périmés affichés comme actuels.
- Retry agressif sur 2G : data et batterie brûlées, serveur martelé à la reconnexion de tous les clients.
- Perte du formulaire quand Android tue l'app : persister les brouillons à chaque frappe importante.

## Contexte Bénin / contraintes réelles
Bénin : coupures réseau et délestage rendent l'offline-first décisif pour commerce, santé, éducation ; tester en mode avion un parcours complet, pas seulement l'écran d'accueil.

## Coûts et limites à annoncer honnêtement
- SDK Expo et React Native : gratuits (open source). Services cloud EAS : plan Free limité (builds et OTA plafonnés), plans payants ensuite — vérifier expo.dev/pricing avant tout engagement.
- Publication : Google Play 25 $ unique ; Apple Developer 99 $/an si iOS/TestFlight/App Store. Aucun compte ni paiement sans accord explicite du client/utilisateur.
- Stripe n'est pas disponible au Bénin en direct : pour encaisser localement, prévoir Mobile Money via SASPay/Flutterwave (voir skill dédiée).

## Critères de succès
- [ ] Parcours principal complet en mode avion, synchro propre à la reconnexion.
- [ ] Aucun doublon après rejeu de la file (idempotence prouvée).
- [ ] États pending/failed visibles et compréhensibles par l'utilisateur.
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
