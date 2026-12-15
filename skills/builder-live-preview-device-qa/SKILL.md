---
name: builder-live-preview-device-qa
description: "Use when: checking an AI builder live preview across mobile, tablet and desktop frames (and QR/Expo-style phone test) for overflow, fluidity and back-navigation before sharing or deploying. Not for: producing device-frame marketing visuals or native store screenshots."
---

# Builder IA — preview live et QA multi-appareils

La preview live est la promesse centrale des builders : voir le site pendant que l'agent
  code, dans des cadres mobile/tablette/desktop (Biela annonce 12 cadres
  téléphone/tablette et un test mobile par QR code type Expo Go). Une preview regardée
  seulement en desktop large laisse passer les débordements mobiles qui tuent un site
  client. Cette skill impose une grille de contrôle.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Matrice minimale

- Mobile 360×740 et 390×844, tablette 768×1024, desktop 1280 et 1440. Le mobile d'abord : la
  clientèle Bénin navigue au téléphone.

- Tester aussi en paysage mobile pour les formulaires et le panier.

- QR code vers un vrai téléphone au moins une fois par livraison : le cadre simulé ne
  reproduit ni le clavier, ni les barres du navigateur, ni la lenteur réseau.

## Contrôles qui comptent

- Zéro débordement horizontal, aucun texte qui sort de sa carte, boutons tactiles ≥ 44 px.

- Retour partout : chaque panneau, modale et étape de commande a un moyen visible de revenir
  en arrière.

- Fluidité : défilement sans saccade, images qui ne font pas sauter la mise en page, vidéos
  qui ne démarrent pas toutes en même temps.

- Texte saisi lisible dans les formulaires, y compris l'autofill du navigateur ; états
  vide/erreur/chargement prévus.

- Prix en FCFA formatés (15 000 F), numéros WhatsApp cliquables, aucun prix inventé.

## Preview ≠ production

- La preview builder peut cacher : lenteur réelle, variables de production absentes, domaine
  et SSL, indexation Google.

- Noter ce qui n'est pas prouvé par la preview et le vérifier après déploiement preview
  Vercel.

- Vérifier l'absence de badge/filigrane du builder sur la preview ET sur le déploiement
  avant de promettre « sans filigrane » au client.

## Exemple concret

Exemple : page produit montres Rolex promo Noël 15 000 F au lieu de 20 000 F. Cadre mobile
  : le prix barré déborde de la carte à 360 px → correction avant partage du lien preview
  au client, pas après.

## Pièges à éviter

- Valider sur le seul cadre desktop par défaut.

- Confondre preview builder et site public : partager l'URL preview comme adresse
  définitive.

- Oublier le vrai téléphone : clavier qui masque le bouton payer, jamais vu en simulation.

## Critères d'acceptation

- [ ] Matrice 360/390/768/1280 vérifiée, débordements corrigés.

- [ ] Test QR sur téléphone réel fait au moins une fois.

- [ ] Limites de la preview listées pour le contrôle post-déploiement.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

