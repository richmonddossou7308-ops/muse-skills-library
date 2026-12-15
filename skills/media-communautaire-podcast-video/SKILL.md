---
name: media-communautaire-podcast-video
description: "Média communautaire : articles, podcast, vidéo. Use when un média local ou une chaîne communautaire publie articles, épisodes audio et vidéos avec grille de programmes et audience WhatsApp. Not for héberger soi-même de grosses vidéos sans budget bande passante, copier des contenus d'autres médias, ou promettre des audiences non mesurées."
---

# Média communautaire : articles, podcast, vidéo

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un média local ou une chaîne communautaire publie articles, épisodes audio et vidéos avec grille de programmes et audience WhatsApp.
- **Not for :** héberger soi-même de grosses vidéos sans budget bande passante, copier des contenus d'autres médias, ou promettre des audiences non mesurées.

## Écrans à construire

1. Accueil : direct ou dernier épisode, à la une, programmes par rubrique
2. Épisode : lecteur audio/vidéo léger, résumé, invités, partage WhatsApp
3. Grille : rendez-vous hebdomadaires, rappels, rediffusions
4. Communauté : chaîne WhatsApp, commentaires modérés, sujets proposés
5. Admin : programmation, brouillons, statistiques d'écoute honnêtes

## Données

- `emission(id, titre, rubrique, animateur, horaire)`
- `episode(id, emission_id, titre, media_url, duree, publie_le, resume)`
- `programme(id, jour, heure, emission_id)`

## Règles spécifiques

- Audio d'abord pour les connexions lentes : version légère de chaque épisode
- Droits vérifiés sur musiques et images avant publication
- Mesures d'audience présentées avec leur source et leur période
- Commentaires modérés, règles affichées, signalement simple

## Stack recommandée
Site statique/CMS léger + hébergement média adaptatif externe ; flux RSS podcast ; PWA pour écoute hors ligne.

## Tests spécifiques

- [ ] Écouter un épisode en 3G démarre en moins de 5 s en qualité audio légère
- [ ] Télécharger un épisode pour écoute hors ligne fonctionne en PWA
- [ ] Partager un épisode affiche titre et visuel corrects sur WhatsApp
- [ ] Programmer un épisode le publie à l'heure sans intervention

## Prérequis et prix honnêtes
Hébergement vidéo au-delà du gratuit = payant. Droits musicaux à la charge du média. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

