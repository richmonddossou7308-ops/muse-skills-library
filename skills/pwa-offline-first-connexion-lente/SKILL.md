---
name: pwa-offline-first-connexion-lente
description: "PWA offline-first pour connexions lentes. Use when une application web au Bénin doit rester utilisable hors ligne et sur 2G/3G : catalogue, cours, formulaires ou commandes synchronisés au retour du réseau. Not for valider la qualité PWA avant stores (pwa-quality), ajouter manifest/service worker générique (enhance-pwa/progressive-web-app), ou promettre l'offline sur des données temps réel critiques."
---

# PWA offline-first pour connexions lentes

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une application web au Bénin doit rester utilisable hors ligne et sur 2G/3G : catalogue, cours, formulaires ou commandes synchronisés au retour du réseau.
- **Not for :** valider la qualité PWA avant stores (pwa-quality), ajouter manifest/service worker générique (enhance-pwa/progressive-web-app), ou promettre l'offline sur des données temps réel critiques.

## Écrans à construire

1. Écran principal utilisable depuis le cache, bandeau discret hors ligne
2. File d'attente des actions : formulaires et commandes en attente de synchronisation
3. Gestion du stockage : contenu téléchargé, taille, suppression par l'utilisateur
4. Mise à jour : nouvelle version proposée sans perdre les données locales
5. Installation : invite au bon moment, icônes et écran de démarrage soignés

## Données

- `cache_contenu(cle, version, date, taille)`
- `action_en_attente(id, type, charge, creee_le, tentatives, statut)`
- `sync_log(id, date, envoyees, conflits)`

## Règles spécifiques

- Offline-first : lire et saisir sans réseau, synchroniser ensuite avec résolution de conflits explicite
- Budget poids : coquille applicative sous 300 Ko compressée, images à la demande
- Aucune perte silencieuse : échec de synchronisation visible avec bouton réessayer
- Données sensibles chiffrées au repos quand c'est possible, purge à la déconnexion

## Stack recommandée
Service worker Workbox, IndexedDB, stratégies cache par type de ressource, synchronisation en arrière-plan avec repli manuel.

## Tests spécifiques

- [ ] Mode avion : l'écran principal et les données déjà vues s'ouvrent instantanément
- [ ] Soumettre un formulaire hors ligne puis reconnecter l'envoie une seule fois
- [ ] Mettre à jour l'application ne vide ni le panier ni la file d'attente
- [ ] Sur 3G lente simulée, premier affichage utile sous 3 s

## Prérequis et prix honnêtes
Gratuit ; pas de frais de store. Notifications push selon navigateur, limites iOS à annoncer. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

