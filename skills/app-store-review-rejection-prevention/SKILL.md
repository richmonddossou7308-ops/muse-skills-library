---
name: app-store-review-rejection-prevention
description: >
  Use when preparing an iOS app for App Review: guideline 4.2 minimum functionality for web-wrapper apps, 3.1.1 in-app purchase vs physical goods, privacy nutrition labels, demo account and review notes, honest Apple costs. Not for Google Play policy or ASO copy.
---

# App Store : éviter les rejets d'App Review prévisibles

## Coûts et prérequis honnêtes
Apple Developer Program : 99 $/an (contre 25 $ une fois chez Google).
Un Mac ou un service de build macOS est nécessaire pour compiler et signer.
La revue prend typiquement de quelques heures à quelques jours ; un rejet
ajoute un aller-retour complet, d'où l'intérêt de prévenir.

## 4.2 Fonctionnalité minimale : le rejet des coquilles web
Une app qui n'est qu'un site web dans une WebView, sans valeur native, est
rejetée. Pour passer : fonctions natives réelles (notifications push,
hors ligne utile, appareil photo, géolocalisation intégrée, partage natif),
navigation pensée mobile, et aucune page cassée ou « en construction ».
Une PWA installable peut être la bonne réponse plutôt qu'une coquille rejetée :
le dire au client avant de facturer une soumission vouée à l'échec.

## 3.1.1 Achats intégrés vs biens physiques
- Contenu et services numériques consommés dans l'app : achat intégré Apple
  obligatoire, commission Apple sur les ventes.
- Biens et services physiques (nourriture, livraison, artisanat, billets
  d'événement réel) : paiement externe autorisé (Mobile Money, carte via
  votre prestataire), c'est le cas de la plupart des commerces béninois.
- Zone grise (cours en ligne, abonnement service) : trancher avant de coder
  le paiement ; ne pas renvoyer vers un paiement web pour du numérique,
  motif de rejet et de retrait.

## Étiquettes de confidentialité (nutrition labels)
Déclarer les données collectées par l'app et ses SDK, par finalité, comme
sur Google Play mais dans la grille Apple. Incohérence avec la politique de
confidentialité ou avec le comportement observé = rejet. Les SDK de suivi
déclenchent en plus App Tracking Transparency : demande d'autorisation
avant tout suivi inter-apps.

## Notes pour la revue et compte démo
1. Fournir un compte de démonstration fonctionnel si l'app exige une
   connexion ; un mur de login sans identifiants = rejet quasi automatique.
2. Expliquer en notes : fonctions à tester, parcours, matériel spécial
   éventuel, et pourquoi telle permission est demandée.
3. Serveur de production accessible pendant la revue ; pas de maintenance
   planifiée le jour de la soumission.
4. Contenu de démo réaliste : pas de Lorem, pas de produits fictifs vides.

## Autres motifs fréquents
- Liens ou mentions d'achat externe pour du numérique, prix incohérents.
- Captures d'écran ne montrant pas l'app réelle ou montrant un autre OS.
- Plantage au lancement, fonction annoncée absente, boutons morts.
- Connexion par compte tiers sans « Sign in with Apple » quand il est exigé.
- Demande de permission sans texte d'usage clair (Info.plist) en français
  si l'app est en français.

## Après un rejet
Lire le motif numéroté, corriger précisément, répondre dans Resolution
Center en décrivant le changement. Contester seulement avec des faits
(guideline citée, capture, vidéo) ; resoumettre sans changement aggrave.

## Critères de validation
- Valeur native démontrable en 2 minutes par un relecteur.
- Modèle de paiement conforme 3.1.1 tranché et documenté.
- Étiquettes de confidentialité alignées SDK + politique.
- Compte démo testé sur build de production, notes de revue rédigées.
