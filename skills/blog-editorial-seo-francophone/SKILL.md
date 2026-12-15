---
name: blog-editorial-seo-francophone
description: "Blog éditorial SEO francophone. Use when un média, une marque ou un expert francophone publie des articles qui se trouvent sur Google et se partagent sur WhatsApp/Facebook, avec auteurs et catégories. Not for écrire un article isolé (blog-writing), traduire un blog (blog-translate), ou publier des contenus copiés ou générés sans relecture."
---

# Blog éditorial SEO francophone

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un média, une marque ou un expert francophone publie des articles qui se trouvent sur Google et se partagent sur WhatsApp/Facebook, avec auteurs et catégories.
- **Not for :** écrire un article isolé (blog-writing), traduire un blog (blog-translate), ou publier des contenus copiés ou générés sans relecture.

## Écrans à construire

1. Accueil éditorial : à la une, derniers articles, catégories, recherche
2. Article : titre, chapô, auteur, date, temps de lecture, sommaire, partage WhatsApp
3. Catégorie et auteur : archives paginées, articles liés
4. Newsletter ou chaîne WhatsApp : inscription simple, désinscription réelle
5. Admin : brouillon, relecture, programmation, image de partage générée

## Données

- `article(id, titre, slug, chapo, corps, auteur_id, categorie, statut, publie_le, image_partage)`
- `auteur(id, nom, bio, photo)`
- `categorie(id, nom, slug, description)`

## Règles spécifiques

- Métadonnées de partage complètes : titre, description, image 1200x630 par article
- URLs propres et stables, redirections si un slug change
- Sources citées et dates affichées ; correction visible quand un fait change
- Lecture mobile confortable : colonne étroite, police lisible, aucun interstitiel bloquant

## Stack recommandée
Astro/Next.js statique ou CMS léger, sitemap et flux RSS, images WebP, hébergement gratuit possible.

## Tests spécifiques

- [ ] Partager un article sur WhatsApp affiche titre, résumé et image corrects
- [ ] Un article programmé paraît à l'heure prévue sans intervention
- [ ] Recherche interne retrouve un article par un mot du corps
- [ ] Page article sous 500 Ko hors images, lisible en 3G

## Prérequis et prix honnêtes
Gratuit hors domaine. Rédaction et relecture restent humaines et chronophages. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

