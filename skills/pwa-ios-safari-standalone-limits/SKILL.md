---
name: pwa-ios-safari-standalone-limits
description: >
  Use when a PWA works on Android but misbehaves on iPhone: no beforeinstallprompt on iOS, manual Add to Home Screen, storage eviction, Web Push only for installed PWAs since iOS 16.4, safe areas and standalone display quirks. Not for Android install prompts or native iOS apps.
---

# PWA sur iPhone : les limites Safari à connaître avant de promettre

## La réalité de départ
Safari iOS implémente les PWA partiellement et différemment de Chrome.
Promettre « installez notre app depuis le navigateur » sans le parcours iOS
produit des utilisateurs bloqués. Concevoir pour les deux, tester sur iPhone.

## Installation : aucun prompt automatique
- `beforeinstallprompt` n'existe pas sur iOS : impossible de déclencher
  l'installation par un bouton.
- Parcours manuel : bouton Partager > « Sur l'écran d'accueil ». Afficher une
  aide visuelle iOS uniquement (détection Safari iOS + non-standalone),
  avec les étapes en français et une flèche vers le bouton Partager.
- Ne pas afficher cette aide sur Android ni si déjà en mode standalone
  (`window.matchMedia('(display-mode: standalone)')` ou
  `navigator.standalone` sur iOS).

## Manifest : ce qu'iOS lit, ce qu'il ignore
- iOS utilise surtout `apple-touch-icon` (180x180) et les meta
  `apple-mobile-web-app-capable`, `apple-mobile-web-app-status-bar-style`.
- Les icônes maskable, captures d'écran du manifest et `shortcuts` sont
  ignorés ou partiels : les garder pour Android, ne pas en dépendre pour iOS.
- `theme-color` est respecté sur les versions récentes ; prévoir un fond de
  démarrage cohérent pour éviter le flash blanc.

## Stockage : éviction réelle
- Safari peut purger les données d'un site non visité depuis environ 7 jours
  (politique anti-traçage), service worker et IndexedDB compris. Une PWA
  installée sur l'écran d'accueil est mieux protégée, sans garantie absolue.
- Conséquence produit : ne jamais stocker uniquement en local une donnée
  irremplaçable ; synchroniser vers le serveur dès que possible et permettre
  l'export (voir pwa-storage-persistence-eviction).
- Les quotas sont plus bas que Chrome ; surveiller `navigator.storage.estimate()`.

## Notifications push : oui, mais installée seulement
- Depuis iOS 16.4, le Web Push fonctionne pour les PWA ajoutées à l'écran
  d'accueil, avec demande de permission déclenchée par un geste utilisateur.
- Dans Safari non installé : pas de push. Le parcours « installez puis
  activez les notifications » doit être expliqué, pas découvert par échec.
- Le payload et le service worker suivent le standard Web Push (VAPID) :
  voir web-push-vapid-notifications pour la mécanique commune.

## Affichage standalone
- `viewport-fit=cover` + `env(safe-area-inset-*)` pour l'encoche et la barre
  d'accueil ; sinon boutons collés aux bords ou cachés.
- Pas de barre d'adresse = pas de bouton retour navigateur : fournir une
  navigation retour interne sur chaque écran profond.
- Les liens externes ouvrent Safari et font « sortir » de l'app : prévenir
  ou intégrer le contenu quand c'est critique (paiement, aide).
- Le clavier virtuel redimensionne différemment : tester les formulaires avec
  champs bas de page sur iPhone réel.

## Ce qui n'existe pas sur iOS (à la date d'écriture)
Background Sync, Periodic Background Sync, `beforeinstallprompt`, API
Bluetooth/NFC/USB web, installation silencieuse. Toute fonction critique
reposant dessus doit avoir un repli iOS explicite.

## Critères de validation
- Installation manuelle guidée testée sur iPhone, icône et nom corrects.
- Ouverture standalone : safe areas respectées, retour interne partout.
- Push reçu sur PWA installée iOS 16.4+, permission demandée en contexte.
- Données critiques jamais uniquement locales ; perte du cache = gêne, pas drame.
