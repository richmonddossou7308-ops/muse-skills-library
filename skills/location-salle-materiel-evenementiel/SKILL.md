---
name: location-salle-materiel-evenementiel
description: "Location de salle et matériel événementiel. Use when une salle des fêtes ou un loueur de matériel (chaises, sono, vaisselle) présente son stock réel, ses tarifs FCFA et prend des réservations datées. Not for une billetterie d'événement public, un e-commerce d'objets neufs, ou promettre un stock non compté."
---

# Location de salle et matériel événementiel

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une salle des fêtes ou un loueur de matériel (chaises, sono, vaisselle) présente son stock réel, ses tarifs FCFA et prend des réservations datées.
- **Not for :** une billetterie d'événement public, un e-commerce d'objets neufs, ou promettre un stock non compté.

## Écrans à construire

1. Catalogue : salle et matériel avec photos réelles, capacité, quantité disponible
2. Tarifs : location, caution, livraison, installation, conditions d'annulation
3. Disponibilité : calendrier par article, demande sur dates précises
4. Réservation : devis automatique indicatif, acompte, confirmation WhatsApp
5. Admin : stock, sorties/retours, casse, clients, soldes restants

## Données

- `article(id, nom, type salle|materiel, quantite_totale, prix_fcfa, caution_fcfa, photos[])`
- `reservation(id, client, date_debut, date_fin, lignes[], acompte, solde, statut)`
- `mouvement(id, article_id, type sortie|retour|casse, quantite, date)`

## Règles spécifiques

- Disponibilité calculée sur quantités et dates, jamais de double location du même stock
- Caution et conditions de casse écrites avant l'acompte
- Devis indicatif distingué de la confirmation ferme après acompte
- État du matériel photographié à la sortie et au retour en cas de litige

## Stack recommandée
Next.js + PostgreSQL, calendrier de disponibilité, devis PDF, confirmation WhatsApp.

## Tests spécifiques

- [ ] Réserver toutes les chaises un samedi les rend indisponibles ce jour-là
- [ ] Le devis additionne location, livraison et caution sans erreur
- [ ] Annulation selon conditions recalcule le remboursement dû
- [ ] Admin voit en un écran les sorties du week-end et les soldes à encaisser

## Prérequis et prix honnêtes
Gratuit en petit volume ; paiement d'acompte en ligne = agrégateur et frais. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

