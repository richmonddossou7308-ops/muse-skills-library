---
name: annuaire-services-locaux-recherche
description: "Annuaire de services locaux avec recherche. Use when une communauté, ville ou association veut un annuaire cherchable de prestataires vérifiés avec fiches, catégories et contact direct. Not for un annuaire national exhaustif, vendre des positions sans le dire, ou publier des numéros sans consentement."
---

# Annuaire de services locaux avec recherche

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une communauté, ville ou association veut un annuaire cherchable de prestataires vérifiés avec fiches, catégories et contact direct.
- **Not for :** un annuaire national exhaustif, vendre des positions sans le dire, ou publier des numéros sans consentement.

## Écrans à construire

1. Recherche : mot-clé, catégorie, quartier, tri par pertinence ou proximité
2. Résultats : cartes compactes, badge vérifié, appel/WhatsApp directs
3. Fiche prestataire : services, tarifs indicatifs, horaires, avis modérés
4. Inscription prestataire : formulaire, validation admin avant publication
5. Admin : modération, doublons, signalements, statistiques de recherche sans résultat

## Données

- `prestataire(id, nom, categories[], quartier, telephone, whatsapp, verifie, statut)`
- `avis(id, prestataire_id, note, texte, statut moderation)`
- `signalement(id, prestataire_id, motif, statut)`

## Règles spécifiques

- Consentement explicite avant publication d'un numéro personnel
- Badge vérifié seulement après contrôle réel, critères affichés
- Avis modérés avant publication, droit de réponse du prestataire
- Recherches sans résultat journalisées pour recruter les catégories manquantes

## Stack recommandée
Next.js + PostgreSQL + recherche plein texte ; carte optionnelle légère ; modération dans l'admin.

## Tests spécifiques

- [ ] Chercher plombier + quartier ne renvoie que des fiches validées correspondantes
- [ ] Un prestataire non validé n'apparaît nulle part en public
- [ ] Signaler une fiche la met en file de modération sans la supprimer d'office
- [ ] Résultats utilisables en 3G, photos miniatures compressées

## Prérequis et prix honnêtes
Gratuit en petit volume ; modération humaine indispensable et non automatisable entièrement. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

