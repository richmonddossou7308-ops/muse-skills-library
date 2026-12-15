---
name: site-vitrine-artisan-services-locaux
description: "Site vitrine artisan et services locaux. Use when un artisan, garage, salon, clinicien ou prestataire local veut être trouvé, montrer ses services et tarifs, et recevoir des demandes qualifiées. Not for le référencement local théorique complet (local-seo-and-service-sites), un e-commerce, ou afficher des tarifs et avis inventés."
---

# Site vitrine artisan et services locaux

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un artisan, garage, salon, clinicien ou prestataire local veut être trouvé, montrer ses services et tarifs, et recevoir des demandes qualifiées.
- **Not for :** le référencement local théorique complet (local-seo-and-service-sites), un e-commerce, ou afficher des tarifs et avis inventés.

## Écrans à construire

1. Accueil : métier, zone desservie, services principaux, appel et WhatsApp immédiats
2. Services : une section par prestation avec prix de départ réel et délai
3. Réalisations ou avant/après réels, avec accord des clients
4. Infos pratiques : horaires, adresse, repères, carte, zones de déplacement
5. Devis : formulaire court photo possible, envoi WhatsApp structuré

## Données

- `prestataire(nom, metier, zones[], horaires, whatsapp, adresse)`
- `service(nom, prix_depart_fcfa, delai, description)`
- `demande(id, service, description, photo, telephone, statut)`

## Règles spécifiques

- Numéro et WhatsApp cliquables sur chaque écran mobile, sans chercher
- Prix de départ honnêtes avec conditions ; devis gratuit seulement si vrai
- Cohérence nom/adresse/téléphone avec la fiche Google et les réseaux
- Photos réelles du lieu et du travail, jamais de banque d'images trompeuse

## Stack recommandée
Site statique rapide, données structurées LocalBusiness, carte légère au clic, hébergement gratuit possible.

## Tests spécifiques

- [ ] Depuis Google Maps ou une recherche locale, l'appel part en deux touches
- [ ] Demande de devis avec photo arrive complète sur WhatsApp
- [ ] Horaires d'ouverture affichent ouvert/fermé selon l'heure réelle
- [ ] Aucun débordement de texte à 320 px de large

## Prérequis et prix honnêtes
Gratuit hors domaine. Fiche Google gratuite mais vérification par le propriétaire requise. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

