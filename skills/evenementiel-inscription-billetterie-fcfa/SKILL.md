---
name: evenementiel-inscription-billetterie-fcfa
description: "Événementiel : inscription + billetterie FCFA. Use when un organisateur au Bénin vend ou distribue des places (conférence, concours, concert, formation) avec inscription, paiement Mobile Money et contrôle à l'entrée. Not for promouvoir un événement sur Luma (event-hosting), la stratégie marketing événementielle (events), ou vendre sans capacité réelle."
---

# Événementiel : inscription + billetterie FCFA

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un organisateur au Bénin vend ou distribue des places (conférence, concours, concert, formation) avec inscription, paiement Mobile Money et contrôle à l'entrée.
- **Not for :** promouvoir un événement sur Luma (event-hosting), la stratégie marketing événementielle (events), ou vendre sans capacité réelle.

## Écrans à construire

1. Page événement : programme, intervenants réels, lieu, date, tarifs FCFA par catégorie
2. Inscription : formulaire court, choix de billet, paiement ou réservation gratuite
3. Billet : QR code unique, nom, catégorie, reçu, ajout au calendrier
4. Admin : jauge en temps réel, liste des inscrits, export, envoi WhatsApp groupé manuel
5. Contrôle entrée : scan QR, déjà entré signalé, mode hors ligne avec synchronisation

## Données

- `evenement(id, titre, date, lieu, capacite, statut)`
- `billet_type(id, nom, prix_fcfa, quota, vente_debut, vente_fin)`
- `inscription(id, evenement_id, nom, telephone, billet_type, paiement_id, code_qr, entre_le)`
- `paiement(id, reference, montant, statut)`

## Règles spécifiques

- Quota strict par catégorie : jamais de survente, liste d'attente quand c'est plein
- QR unique non devinable, un seul passage valide, doublon refusé à l'entrée
- Remboursement et annulation tracent le billet comme invalide
- Données des inscrits visibles uniquement par l'organisateur, export journalisé

## Stack recommandée
Next.js + PostgreSQL + agrégateur Mobile Money si payant + génération QR côté serveur ; scanner via caméra du navigateur.

## Tests spécifiques

- [ ] Acheter le dernier billet ferme la catégorie et propose la liste d'attente
- [ ] Scanner deux fois le même QR refuse le second passage avec l'heure du premier
- [ ] Inscription gratuite complète en moins de 2 minutes sur mobile
- [ ] Jauge admin égale au nombre d'inscriptions confirmées, paiements échoués exclus

## Prérequis et prix honnêtes
Gratuit si billets gratuits ; agrégateur payant par transaction sinon. Compte marchand requis. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

