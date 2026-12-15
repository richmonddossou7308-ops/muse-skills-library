---
name: association-ong-site-dons-adhesion
description: "Association/ONG : site, adhésion et dons. Use when une association ou ONG présente ses actions réelles, recrute des membres et reçoit dons ou cotisations Mobile Money avec transparence. Not for une cagnotte publique non déclarée, promettre une déductibilité fiscale non vérifiée, ou publier des bénéficiaires sans consentement."
---

# Association/ONG : site, adhésion et dons

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une association ou ONG présente ses actions réelles, recrute des membres et reçoit dons ou cotisations Mobile Money avec transparence.
- **Not for :** une cagnotte publique non déclarée, promettre une déductibilité fiscale non vérifiée, ou publier des bénéficiaires sans consentement.

## Écrans à construire

1. Accueil : mission, actions récentes datées, chiffres vérifiables, appel à adhérer/donner
2. Actions : projets avec budget, avancement, photos consenties, résultats
3. Adhésion : formulaire, cotisation FCFA, carte de membre numérique
4. Don : montants libres ou suggérés, Mobile Money, reçu, don anonyme possible
5. Transparence : rapports, bureau, statuts, contacts officiels

## Données

- `projet(id, titre, budget_fcfa, collecte_fcfa, statut, photos[])`
- `membre(id, nom, telephone, cotisation_statut, depuis)`
- `don(id, montant, donateur_optionnel, projet_id, paiement_id, recu)`

## Règles spécifiques

- Consentement écrit avant toute photo identifiable de bénéficiaire, mineurs en particulier
- Montants collectés affichés seulement s'ils sont réconciliés avec les paiements
- Reçu pour chaque don et cotisation, référence vérifiable
- Gouvernance visible : bureau nommé, rapports datés, aucun chiffre inventé

## Stack recommandée
Site statique + CMS léger + agrégateur Mobile Money pour dons/cotisations ; reçus PDF.

## Tests spécifiques

- [ ] Donner 1 000 F produit un reçu et met à jour le total du projet après confirmation
- [ ] Adhérer puis payer la cotisation génère la carte de membre
- [ ] Une photo sans consentement ne peut pas être publiée depuis l'admin
- [ ] Rapports et statuts téléchargeables en PDF léger

## Prérequis et prix honnêtes
Agrégateur : frais par transaction, compte de l'association requis. Hébergement gratuit possible. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

