---
name: reservation-rendez-vous-salon-clinique
description: "Réservation de rendez-vous salon/clinique. Use when un salon, une clinique, un coach ou un garage prend des rendez-vous en ligne avec créneaux réels, rappels WhatsApp et annulation simple. Not for un scheduler de qualification commerciale type Calendly (scheduler-and-booking-design), un dossier médical complet, ou confirmer sans disponibilité réelle."
---

# Réservation de rendez-vous salon/clinique

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un salon, une clinique, un coach ou un garage prend des rendez-vous en ligne avec créneaux réels, rappels WhatsApp et annulation simple.
- **Not for :** un scheduler de qualification commerciale type Calendly (scheduler-and-booking-design), un dossier médical complet, ou confirmer sans disponibilité réelle.

## Écrans à construire

1. Choix du service : durée et prix FCFA affichés avant le créneau
2. Créneaux : jours et heures réellement libres, fermetures et congés respectés
3. Coordonnées : nom, téléphone, note utile, confirmation immédiate
4. Rappel : message WhatsApp la veille, lien annuler/reporter sans compte
5. Admin : agenda du jour, absences, blocage de créneaux, historique client

## Données

- `service(id, nom, duree_min, prix_fcfa)`
- `creneau(id, praticien, debut, fin, statut libre|reserve|bloque)`
- `rendez_vous(id, service_id, creneau_id, client, telephone, statut, cree_le)`

## Règles spécifiques

- Double réservation impossible : verrouillage transactionnel du créneau
- Annulation libère le créneau et prévient l'établissement
- Données de santé minimales : motif court seulement, accès restreint
- Fuseau et formats locaux : dates en français, téléphone au format béninois validé

## Stack recommandée
Next.js + PostgreSQL, rappels WhatsApp manuels ou via fournisseur déclaré, agenda admin mobile.

## Tests spécifiques

- [ ] Deux clients visant le même créneau : un seul obtient la confirmation
- [ ] Annuler via le lien libère le créneau visible par les autres
- [ ] Rappel de la veille contient service, heure et lien d'annulation
- [ ] Réserver en moins d'une minute sur mobile, retour arrière à chaque étape

## Prérequis et prix honnêtes
Gratuit en manuel WhatsApp ; envoi automatisé = fournisseur payant et compte requis. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


## Fluidité premium et mobile-first (non négociable)
- Concevoir d'abord pour 360 px de large, majorité mobile au Bénin, puis élargir.
- Zéro débordement : aucun texte ne sort de sa carte, aucun bouton ne chevauche un autre, testé à 320, 360, 768 et 1280 px.
- Retour arrière visible sur chaque écran secondaire ; le bouton retour du navigateur restaure filtre, scroll et saisie.
- Formulaires lisibles : étiquettes au-dessus des champs, texte saisi sombre sur fond clair y compris l'autofill, erreurs en français sous le champ concerné, clavier adapté (tel, numeric).
- Zones tactiles d'au moins 44 px, actions principales atteignables au pouce, barre d'action fixe seulement si elle ne masque pas de contenu.
- Animations courtes et utiles (150-300 ms), respect de prefers-reduced-motion, aucun effet qui retarde l'action principale.
- Images réelles compressées en WebP, dimensions déclarées pour éviter les sauts de mise en page, chargement paresseux sous la ligne de flottaison.
- Connexions lentes : contenu utile avant les médias, squelettes légers, reprise après coupure sans perdre la saisie.

## Règles métier et honnêteté
- Ne jamais inventer prix, avis, stock, dates, partenaires ou résultats : sans donnée réelle, la section disparaît ou affiche un état vide honnête.
- Argent en FCFA entiers, formatés avec espaces (15 000 F) ; frais, cautions et conditions affichés avant l'engagement.
- WhatsApp est le canal de conversion par défaut : messages préremplis structurés, numéro au format international sans espaces dans les liens.
- Données personnelles minimales, consentement avant publication, accès admin restreint par rôle.
- Chaque action irréversible demande confirmation et laisse une trace consultable.

## Méthode de construction
1. Recueillir les faits réels : offre, prix, zones, horaires, médias, numéro WhatsApp, conditions.
2. Choisir la stack la plus simple qui tient les règles ci-dessus ; statique dès que possible.
3. Construire les écrans dans l'ordre du parcours utilisateur, mobile d'abord.
4. Brancher les données et l'admin seulement là où le propriétaire doit modifier sans développeur.
5. Tester sur téléphone réel ou émulation 360 px en réseau lent, corriger débordements et lenteurs.
6. Livrer avec accès admin, sauvegarde, et mode d'emploi court en français pour le propriétaire.

## Critères d'acceptation généraux
- Premier écran compréhensible en cinq secondes : qui, quoi, où, prix ou action.
- Aucun débordement ni chevauchement aux largeurs testées, captures à l'appui.
- Parcours principal complet en moins de deux minutes sur mobile.
- Poids et temps de chargement mesurés en 4G lente simulée, chiffres rapportés honnêtement.
- Retour arrière, reprise de saisie et états vides/erreur vérifiés un par un.

