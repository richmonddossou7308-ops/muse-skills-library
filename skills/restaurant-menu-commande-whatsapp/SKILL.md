---
name: restaurant-menu-commande-whatsapp
description: "Restaurant : menu QR + commande WhatsApp. Use when un restaurant, maquis ou pâtisserie veut un menu mobile accessible par QR code avec panier envoyé en commande WhatsApp, prix FCFA. Not for un brief de design de menu papier (menu-design-brief), une caisse POS complète, ou un paiement en ligne non branché."
---

# Restaurant : menu QR + commande WhatsApp

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un restaurant, maquis ou pâtisserie veut un menu mobile accessible par QR code avec panier envoyé en commande WhatsApp, prix FCFA.
- **Not for :** un brief de design de menu papier (menu-design-brief), une caisse POS complète, ou un paiement en ligne non branché.

## Écrans à construire

1. Menu : catégories, plats avec photo réelle, prix FCFA, badge épuisé du jour
2. Fiche plat : description, suppléments, quantité, note pour la cuisine
3. Panier : récapitulatif, total, livraison ou retrait, zone et frais
4. Commande : nom, téléphone, adresse ou point de repère, envoi WhatsApp structuré
5. Admin cuisine : plats du jour, épuisés, horaires, fermeture exceptionnelle

## Données

- `plat(id, nom, categorie, prix_fcfa, photo, disponible, supplements[])`
- `commande(id, lignes[], total, mode, zone, client, telephone, statut, creee_le)`
- `zone(nom, frais_fcfa, delai_estime)`

## Règles spécifiques

- Le total WhatsApp égale exactement le total affiché, suppléments et livraison inclus
- Un plat épuisé ne peut pas être ajouté au panier
- Horaires et fermeture affichés avant la commande, pas après
- QR code testé imprimé en taille réelle, menu utilisable sans compte ni application

## Stack recommandée
PWA légère ou page statique + données JSON/admin simple ; panier local ; commande par lien wa.me structuré ; QR généré localement.

## Tests spécifiques

- [ ] Scanner le QR ouvre le menu en moins de 3 s sur 4G lente
- [ ] Commander 2 plats + supplément produit un message WhatsApp complet et juste au franc près
- [ ] Passer un plat en épuisé le bloque immédiatement côté client
- [ ] Panier conservé après fermeture accidentelle de l'onglet

## Prérequis et prix honnêtes
Gratuit hors domaine et impression QR. Aucun frais de plateforme de commande. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

