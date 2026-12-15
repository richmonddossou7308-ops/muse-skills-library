---
name: catalogue-produits-demande-devis-whatsapp
description: "Catalogue produits + demande de devis WhatsApp. Use when un vendeur ou grossiste montre son catalogue avec prix FCFA et reçoit des demandes de devis structurées sur WhatsApp, sans paiement en ligne. Not for un e-commerce avec panier et checkout payant, un catalogue sans prix alors que les prix sont connus, ou des stocks inventés."
---

# Catalogue produits + demande de devis WhatsApp

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un vendeur ou grossiste montre son catalogue avec prix FCFA et reçoit des demandes de devis structurées sur WhatsApp, sans paiement en ligne.
- **Not for :** un e-commerce avec panier et checkout payant, un catalogue sans prix alors que les prix sont connus, ou des stocks inventés.

## Écrans à construire

1. Catalogue : catégories, recherche, filtres prix, produits avec photos réelles
2. Fiche produit : variantes, prix FCFA, minimum de commande, disponibilité honnête
3. Sélection : liste de demande avec quantités, total estimatif
4. Envoi : message WhatsApp structuré avec références et quantités
5. Admin : produits, prix, ruptures, import de liste, produits mis en avant

## Données

- `produit(id, reference, nom, categorie, prix_fcfa, variantes[], stock_statut, photos[])`
- `demande(id, lignes[], client, telephone, total_estime, statut, creee_le)`

## Règles spécifiques

- Total annoncé comme estimatif tant que le vendeur n'a pas confirmé stock et livraison
- Référence produit stable citée dans chaque demande
- Rupture affichée immédiatement, produit jamais supprimé sans redirection
- Photos réelles et prix datés ; promo seulement si prix barré réel

## Stack recommandée
Catalogue statique ou CMS léger + sélection locale + wa.me structuré ; recherche instantanée côté client en petit volume.

## Tests spécifiques

- [ ] Composer une demande de 5 produits envoie références, quantités et total estimatif exacts
- [ ] Passer un produit en rupture le bloque dans les nouvelles demandes
- [ ] Recherche retrouve un produit par référence partielle
- [ ] Catalogue de 200 produits reste fluide sur téléphone d'entrée de gamme

## Prérequis et prix honnêtes
Gratuit hors domaine. Aucun frais de transaction, aucun paiement en ligne. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

