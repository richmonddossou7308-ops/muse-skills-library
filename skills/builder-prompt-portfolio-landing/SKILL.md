---
name: builder-prompt-portfolio-landing
description: "Use when: prompting an AI app builder to create a portfolio or landing page that converts — one offer, proof, WhatsApp/contact call to action, fast on mobile. Not for: landing-page copywriting alone (landing-page-copy), conversion audits (landing-page-audit), or a full multi-page corporate site."
---

# Prompt builder — portfolio et landing page

Une landing page n'a qu'un travail : faire passer un visiteur mobile, souvent
arrivé d'un statut WhatsApp ou d'un réseau social, de « c'est quoi ? » à
« je contacte ». Le builder génère volontiers une page longue et décorative ;
le prompt doit imposer une offre unique, une preuve réelle et un appel à
l'action visible sans défilement.

## Structure qui convertit
1. **Premier écran** : qui, quoi, pour qui, ville ; bouton d'action principal
   (WhatsApp, appeler, commander) visible immédiatement ; photo réelle ou
   visuel de marque, pas une image générique de bureau.
2. **Preuve** : réalisations réelles avec photos, chiffres vérifiables,
   témoignages réels nommés avec accord. Aucun avis inventé, aucun logo de
   client fictif.
3. **Offre détaillée** : services/produits avec prix en FCFA quand le client
   accepte de les afficher ; sinon « devis sur WhatsApp » assumé.
4. **Processus** : 3-4 étapes simples (contact → devis → réalisation →
   livraison) pour rassurer sur la suite.
5. **Questions fréquentes** : vraies objections (délai, paiement Mobile
   Money, zone desservie), réponses courtes.
6. **Appel final** : répéter l'action principale, numéro visible, horaires.

Pour un portfolio : grille de projets réels, chaque projet = image entière,
rôle tenu, résultat ; page détail avec retour ; pas de projets de
démonstration présentés comme des commandes clients.

## Gabarit prêt à copier
```text
Crée une landing page mobile d'abord pour {activité} à {ville}, Bénin.
Objectif unique : amener le visiteur à {WhatsApp/appeler/commander}.
Premier écran : nom, promesse en une phrase ({promesse}), ville,
photo réelle fournie, bouton {action} visible sans défilement,
numéro {numéro} cliquable.
Sections dans cet ordre : preuves réelles ({réalisations/chiffres
fournis}), offre avec prix en FCFA ({liste}), processus en 4 étapes,
questions fréquentes ({questions réelles}), appel final avec numéro
et horaires {horaires}.
Contenu réel fourni : {textes, photos, prix}. N'invente aucun avis,
aucun chiffre, aucun client, aucune promotion.
Design : Brand Kit ci-joint ; premium et fluide ; zéro texte qui
déborde sur 360px ; images légères et chargement paresseux hors
premier écran ; français ; aucun filigrane ; vidéo éventuelle 720p
sans démarrage automatique sonore.
Interdits : compte à rebours fictif, pop-up intrusive, formulaire
long avant le premier contact, texte tronqué dans les cartes.
Vérifie : bouton d'action visible sur le premier écran mobile,
chargement rapide sur connexion lente, tous les prix en FCFA,
chaque photo correspond à une réalisation réelle.
Commence par le premier écran + preuves, puis attends ma validation.
```

## Vitesse et partage
Titre et description soignés pour l'aperçu WhatsApp/Facebook (image de
partage 1200x630 aux couleurs de la marque), favicon au logo, page légère :
sur un forfait data prépayé, chaque mégaoctet compte. Tester le lien partagé
dans WhatsApp avant de diffuser : l'aperçu est souvent la première impression.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
