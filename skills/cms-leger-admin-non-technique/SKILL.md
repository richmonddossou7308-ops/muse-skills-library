---
name: cms-leger-admin-non-technique
description: "CMS léger pour admin non-technique (brouillon/publié). Use when un propriétaire non-technique doit publier lui-même articles, produits, annonces ou pages avec brouillon, aperçu et publié, sans toucher au code. Not for un blog Next.js+Sanity d'entreprise (building-blog), un CMS headless complexe multi-équipes, ou laisser l'admin modifier la mise en page librement."
---

# CMS léger pour admin non-technique (brouillon/publié)

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un propriétaire non-technique doit publier lui-même articles, produits, annonces ou pages avec brouillon, aperçu et publié, sans toucher au code.
- **Not for :** un blog Next.js+Sanity d'entreprise (building-blog), un CMS headless complexe multi-équipes, ou laisser l'admin modifier la mise en page librement.

## Écrans à construire

1. Tableau de bord : contenus récents, brouillons en attente, bouton Nouveau en évidence
2. Liste des contenus : recherche, filtre par statut, actions dupliquer/archiver
3. Éditeur : titre, image de couverture, texte riche simple, champs métier guidés
4. Aperçu fidèle mobile et bureau avant publication
5. Médiathèque : envoi photo depuis téléphone, compression automatique, texte alternatif demandé

## Données

- `contenu(id, type, titre, slug, statut brouillon|en_relecture|publie|archive, corps, couverture, auteur, publie_le, maj_le)`
- `media(id, url, alt, poids, largeur)`
- `utilisateur(id, nom, role admin|editeur|auteur)`
- `revision(id, contenu_id, instantane, auteur, date)`

## Règles spécifiques

- Statuts stricts : seul un admin publie ; un auteur soumet en relecture
- Sauvegarde automatique du brouillon toutes les 10 s et restauration après coupure
- Chaque publication garde la révision précédente, retour arrière en un clic
- Slugs uniques générés, jamais modifiés après publication sans redirection 301

## Stack recommandée
Next.js + base PostgreSQL managée (Neon/Supabase niveau gratuit avec limites) ou Astro + fichiers Markdown si un seul éditeur ; images compressées côté serveur.

## Tests spécifiques

- [ ] Un non-technique publie un article complet en moins de 3 minutes sans aide
- [ ] Fermer l'onglet pendant l'édition puis revenir retrouve le brouillon intact
- [ ] Publier puis dépublier retire la page publique et la met en noindex
- [ ] Texte saisi lisible en clair, y compris l'autofill du navigateur, sur fond contrasté

## Prérequis et prix honnêtes
Niveaux gratuits possibles avec quotas ; base et stockage au-delà = payant. Le dire avant de choisir. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

