---
name: ios-sans-mac-xtool-conformite
description: >-
  Évalue et encadre la création d'une app iPhone sans Mac avec xtool (Linux ou
  Windows/WSL) : compilation SwiftPM, signature, installation USB sur son propre
  iPhone, limites du compte Apple gratuit, conformité à la licence Xcode/SDK
  d'Apple, et ce qui reste impossible sans Apple Developer Program. Use when
  [nom] asks about xtool, building an iOS app without a Mac, sideloading his
  own SwiftUI app, or avoiding the 99 USD/year Apple fee. Not for App Store or
  TestFlight submission (use eas-app-stores), not for Expo/React Native builds
  (use eas-build-profiles-credentials), not for jailbreak or installing other
  people's apps.
---

# iOS sans Mac avec xtool — porte conformité d'abord

## Ce que xtool fait réellement

xtool (xtool-org/xtool, MIT) est un remplacement partiel et multiplateforme de
Xcode : il transforme un paquet SwiftPM en app iOS, la signe et l'installe par
USB sur un iPhone branché, depuis Linux, Windows via WSL, ou macOS. Il parle
aux services développeur d'Apple pour enregistrer l'appareil, créer certificat,
App ID et profil d'approvisionnement.

Il ne fait pas : simulateur iPhone sous Linux/Windows, envoi à App Store
Connect, TestFlight, projets Flutter/React Native/Kotlin (demandes ouvertes),
installation sans câble. Le modèle de projet vise iOS 17 minimum.

## Le point de conformité, avant toute installation

xtool ne distribue aucun logiciel Apple, mais son installation exige de
télécharger soi-même Xcode.xip depuis Apple, d'accepter la licence, puis
d'extraire le SDK iOS sur un PC. Or le Xcode and Apple SDKs Agreement
autorise l'exécution uniquement sur un produit de marque Apple sous macOS ;
les clauses 2.5 et 2.7 interdisent d'utiliser les SDK séparément ou de les
installer/lancer sur un ordinateur non-Apple. Le Developer Program License
Agreement dit la même chose pour ses membres.

Conséquence pratique : compiler sur Linux/Windows avec le SDK extrait est
techniquement possible mais hors du cadre écrit du contrat Apple. Aucune
action publique d'Apple contre xtool n'est connue, ce qui ne prouve ni
autorisation ni absence de risque. Ne jamais présenter cette voie comme
« conforme » ou « approuvée par Apple ». Pour un produit commercial ou
client, préférer une voie dans le cadre : Mac propre, Mac loué/hébergé
contrôlé, runners macOS CI, ou EAS Build.

## Compte gratuit contre programme payant

- Compte Apple gratuit (Personal Team) : tester sur ses propres appareils,
  jusqu'à 10 App IDs et 3 appareils expirant après 7 jours, 3 apps par
  appareil, profils expirant 7 jours après émission. L'app cesse de
  s'ouvrir après une semaine : recompiler et réinstaller par câble.
  Capacités avancées et distribution réservées au programme payant.
- Apple Developer Program : 99 USD par an, obligatoire pour App Store
  Connect, TestFlight (jusqu'à 10 000 testeurs externes) et distribution.
  En compte individuel, le nom légal s'affiche comme vendeur.
- xtool connexion : clé API App Store Connect seulement avec programme
  payant ; mot de passe avec tout identifiant Apple mais via des API privées
  Apple, émulation et service tiers d'identifiant d'appareil. Ne jamais
  brancher l'identifiant Apple principal ; mot de passe et code 2FA tapés
  par le propriétaire seul, jamais en chat ni dans le code.

## Décision pour [nom]

Marché principal Android au Bénin : la voie rationnelle reste Android
d'abord (Expo/EAS gratuit en prototype, Google Play 25 USD unique avec
test fermé 12 testeurs 14 jours), web Vercel/Neon/SASPay/WhatsApp pour
vendre maintenant. xtool n'a de sens que comme expérimentation personnelle
sur son propre iPhone, en connaissance du risque licence, app simple
SwiftUI sans capacité avancée, réinstallation hebdomadaire acceptée.
Aucun paiement de store, aucune identité, aucun compte sans son accord
explicite ; frais et identité sont ses gestes seuls.

## Avant de lancer quoi que ce soit

1. Dire le risque licence et attendre son oui explicite.
2. Vérifier iPhone iOS 17+, câble, mode développeur, confiance appareil.
3. Sous Windows : WSL + passage USB, étape la plus fragile ; prévoir le
   contournement iTunes documenté, pare-feu relu ligne par ligne.
4. Swift et usbmuxd installés depuis les sources officielles ; binaire
   xtool relu, jamais de script distant aveugle, sudo par le propriétaire.
5. Compiler d'abord sans installer, vérifier sur l'appareil réel, noter
   la date d'expiration des 7 jours dans le journal du projet.
