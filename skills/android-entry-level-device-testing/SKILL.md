---
name: android-entry-level-device-testing
description: >
  Use when validating an app or PWA on the Android phones actually used in Benin: 2-3 GB RAM, Android Go, Tecno/Infinix/Itel battery killers, low storage, 720p screens; building a small real-device test matrix and release checks. Not for emulator-only CI or flagship performance tuning.
---

# Tester sur les téléphones réels : Android entrée de gamme

## Le parc à viser
Tecno, Infinix, Itel et Samsung d'entrée de gamme dominent : 2-4 Go de RAM,
stockage 32-64 Go souvent plein, écrans 720p, Android parfois en édition Go,
et des gestionnaires de batterie agressifs qui tuent les apps en arrière-plan.
Un test uniquement sur émulateur ou flagship ne valide pas ce parc.

## Matrice de test minimale viable
1. Un appareil 2-3 Go de RAM récent (la cible médiane).
2. Un appareil plus ancien ou Android Go si la cible l'inclut.
3. Le téléphone du client ou d'un utilisateur réel quand c'est possible :
   c'est le test qui compte le plus.
À défaut d'appareils : services de test sur appareils réels, en gardant en
tête leur coût et la latence ; l'émulateur sert à la logique, pas au ressenti.

## Ce qu'il faut vérifier spécifiquement
- Installation avec peu d'espace libre : taille de téléchargement et taille
  installée assumées ; message clair si l'espace manque.
- Démarrage à froid après redémarrage, et reprise après que le système a tué
  l'app en arrière-plan : l'état (panier, formulaire) doit survivre.
- Notifications et sync après fermeture depuis les récentes, sur Tecno/Infinix :
  si le constructeur tue l'app, guider vers l'autorisation d'arrière-plan
  plutôt que promettre une livraison garantie.
- Permissions refusées une à une : l'app reste utilisable en mode dégradé.
- Réseau 3G réel ou limité, coupures pendant les actions critiques.
- Écran 720p et grande taille de police système : aucun texte coupé, aucun
  bouton hors écran ; les utilisateurs âgés augmentent la police.

## Conditions de test honnêtes
- Batterie faible et mode économie d'énergie activés pendant un parcours.
- Plusieurs apps ouvertes avant le test pour presser la mémoire.
- Cache froid et données effacées pour le premier lancement, puis deuxième
  lancement pour mesurer le gain du cache.
- Données mobiles comptées : noter les Mo consommés par le parcours principal.

## Automatiser ce qui peut l'être
- Tests d'interface sur les parcours critiques en CI (émulateur) pour la
  non-régression logique.
- Rapports pré-lancement Google Play : exécution sur appareils réels variés,
  lire les crashs et captures avant chaque production.
- Crash reporting en production avec modèle d'appareil et RAM : les crashs
  concentrés sur un constructeur sont un signal, pas du bruit.

## Décisions produit qui en découlent
- Fonction qui exige 4 Go de RAM : la dégrader proprement sur 2 Go plutôt
  que planter ; détecter la classe de mémoire et adapter (images, animations).
- Mise à jour obligatoire trop fréquente : chaque téléchargement coûte de la
  data ; regrouper les versions, éviter de forcer pour du cosmétique.
- Support : demander modèle et version Android dans tout signalement, avec
  un écran « À propos » qui les affiche prêts à copier.

## Critères de validation
- Parcours critique complet réussi sur l'appareil le plus faible de la matrice.
- Reprise après kill système sans perte de saisie.
- Aucun texte coupé en 720p avec police système agrandie.
- Consommation data du parcours principal mesurée et assumée.
