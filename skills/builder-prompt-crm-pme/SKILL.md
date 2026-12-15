---
name: builder-prompt-crm-pme
description: "Use when: prompting an AI app builder to create a small-business CRM — contacts, pipeline, follow-ups, WhatsApp/email touchpoints, roles and privacy. Not for: enterprise Salesforce/HubSpot administration, CRM data hygiene audits (crm-hygiene-check), or marketing automation campaigns."
---

# Prompt builder — CRM pour PME

Un CRM généré sans cadrage devient un tableau de bord décoratif : graphiques
partout, aucun suivi réel. Le besoin d'une PME (boulangerie, garage,
boutique, agence) tient en quatre questions : qui sont mes clients, où en
est chaque affaire, qui dois-je relancer aujourd'hui, qui a le droit de voir
quoi. Le prompt doit partir de là.

## Modèle de données minimal
- **Contact** : nom, téléphone (format béninois +229), WhatsApp, ville/
  quartier, source (WhatsApp, boutique, recommandation), notes, date de
  dernier échange.
- **Affaire** : client, produit/service, montant en FCFA, étape du pipeline,
  date de relance, responsable, historique.
- **Pipeline** : étapes courtes et réelles, ex. Nouveau → Contacté → Devis
  envoyé → Confirmé → Livré/Payé → Perdu (avec raison). Pas d'étapes
  importées d'un logiciel américain si l'activité ne les vit pas.
- **Relance** : tâche datée rattachée à un contact, vue « Aujourd'hui »
  en premier écran après connexion.
- **Rôles** : propriétaire (tout), employé (ses clients), lecture seule.
  Un employé ne voit ni les montants globaux ni les clients des autres
  si le patron ne le veut pas — le dire explicitement dans le prompt.

## Gabarit prêt à copier
```text
Crée un CRM web mobile d'abord pour {activité} à {ville}, Bénin.
Objectif : ne plus perdre de client ni de relance.
Utilisateurs : propriétaire (accès total), employés (leurs contacts
seulement). Connexion obligatoire, aucune donnée visible sans compte.
Écrans : 1) Aujourd'hui : relances du jour et en retard, affaires à
relancer, accès rapide WhatsApp/appel par contact.
2) Contacts : recherche par nom/téléphone, filtres par source et ville,
fiche contact avec historique complet et bouton WhatsApp.
3) Pipeline : colonnes {étapes}, cartes avec client, montant FCFA,
date de relance ; glisser ou bouton pour changer d'étape.
4) Affaire : détail, montant, échéances, notes horodatées, retour.
5) Réglages : utilisateurs et rôles, étapes du pipeline, export CSV.
Données : démarre vide avec un état vide propre et un bouton
« Ajouter un contact » ; n'invente aucun client ni chiffre.
Règles : téléphone unique par contact (doublon signalé), montant en
FCFA, relance passée = badge rouge, suppression = confirmation.
Design : Brand Kit ci-joint ; dense mais lisible, corps 16px mobile ;
zéro débordement ; retour sur chaque panneau ; français.
Interdits : graphiques décoratifs sans données réelles, envoi
automatique de messages sans validation, accès public aux données.
Vérifie : créer un contact, créer une affaire, la faire avancer,
programmer une relance hier → elle apparaît en retard aujourd'hui ;
un employé ne voit pas les contacts d'un autre.
Commence par Connexion + Aujourd'hui + Contacts, puis validation.
```

## Points de vigilance
- **Confidentialité** : base de clients = donnée sensible ; authentification
  réelle (Supabase Auth ou équivalent), règles d'accès par rôle côté base,
  pas seulement des boutons cachés dans l'interface.
- **Export** : CSV des contacts dès la v1 ; un CRM sans export enferme la
  PME dans le builder.
- **WhatsApp** : liens wa.me pré-remplis plutôt qu'envois automatiques ;
  l'automatisation de masse sans accord expose le numéro au bannissement.
- **Hors-ligne / réseau lent** : listes paginées, pas de chargement de
  5 000 contacts d'un coup.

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
