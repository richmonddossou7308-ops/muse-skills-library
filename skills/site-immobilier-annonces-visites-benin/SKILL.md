---
name: site-immobilier-annonces-visites-benin
description: "Site immobilier annonces + visites (Bénin). Use when une agence ou un démarcheur au Bénin publie locations et ventes avec filtres par quartier, budget FCFA et demandes de visite sur WhatsApp. Not for écrire la description d'une annonce isolée (property-listing), une landing luxe cinématique (velar-luxury-real-estate), ou publier des biens non vérifiés."
---

# Site immobilier annonces + visites (Bénin)

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une agence ou un démarcheur au Bénin publie locations et ventes avec filtres par quartier, budget FCFA et demandes de visite sur WhatsApp.
- **Not for :** écrire la description d'une annonce isolée (property-listing), une landing luxe cinématique (velar-luxury-real-estate), ou publier des biens non vérifiés.

## Écrans à construire

1. Recherche : ville, quartier, type, budget max FCFA, pièces, meublé ou non
2. Liste d'annonces : photo, prix, quartier, surface, badge disponible/réservé/loué
3. Fiche bien : galerie, caractéristiques, conditions (caution, avance, frais), carte approximative
4. Demande de visite : créneaux, nom, téléphone, envoi WhatsApp à l'agence
5. Admin : publier, marquer loué, renouveler, signaler doublons

## Données

- `bien(id, titre, type, transaction location|vente, prix_fcfa, quartier, ville, pieces, surface, meuble, statut, photos[], conditions)`
- `visite(id, bien_id, nom, telephone, creneau, statut)`
- `agent(id, nom, whatsapp, zones[])`

## Règles spécifiques

- Conditions financières complètes sur la fiche : loyer, caution, avance, frais d'agence, sans surprise à la visite
- Un bien loué ou vendu sort des résultats par défaut le jour même
- Photos réelles du bien, filigrane léger optionnel, jamais de photo d'illustration trompeuse
- Localisation approximative publique, adresse exacte seulement après contact qualifié

## Stack recommandée
Next.js/Astro + PostgreSQL + recherche par filtres indexés ; cartes via tuiles libres ; images WebP redimensionnées à l'envoi.

## Tests spécifiques

- [ ] Filtrer Cotonou + 2 pièces + budget max ne montre que des biens disponibles correspondants
- [ ] Demander une visite envoie à l'agence bien, créneau et téléphone en un message
- [ ] Marquer un bien loué le retire de la recherche publique immédiatement
- [ ] Fiche lisible sur 360 px, prix et conditions sans débordement ni zoom forcé

## Prérequis et prix honnêtes
Gratuit en petit volume ; stockage photos et domaine au-delà = payant. Aucune commission inventée. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

