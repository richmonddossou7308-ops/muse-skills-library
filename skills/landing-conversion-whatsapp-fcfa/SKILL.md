---
name: landing-conversion-whatsapp-fcfa
description: "Landing page qui convertit vers WhatsApp (FCFA). Use when une offre unique (produit, pack, promo, service) au Bénin doit convertir un trafic Facebook/TikTok/WhatsApp en commandes ou demandes sur WhatsApp, prix en FCFA. Not for rédiger seulement le texte d'une landing SaaS (landing-page), un site complet multi-pages, ou promettre un résultat non prouvé."
---

# Landing page qui convertit vers WhatsApp (FCFA)

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une offre unique (produit, pack, promo, service) au Bénin doit convertir un trafic Facebook/TikTok/WhatsApp en commandes ou demandes sur WhatsApp, prix en FCFA.
- **Not for :** rédiger seulement le texte d'une landing SaaS (landing-page), un site complet multi-pages, ou promettre un résultat non prouvé.

## Écrans à construire

1. Hero : bénéfice, photo réelle du produit, prix barré seulement si vrai, CTA WhatsApp
2. Preuve : démonstration courte, avis réels, quantité ou délai seulement si réels
3. Détails : contenu exact de l'offre, livraison (zones, frais, délai), paiement à la livraison ou Mobile Money
4. FAQ objections : prix, livraison, garantie, retour, zones non desservies
5. CTA final répété + barre d'action fixe mobile prix + bouton

## Données

- `offre(titre, prix_fcfa, prix_barre, stock_reel, date_fin_reelle)`
- `zone_livraison(nom, frais_fcfa, delai)`
- `faq(question, reponse)`
- `preuve(type, media, source, date)`

## Règles spécifiques

- Un seul objectif, un seul CTA répété ; aucun lien sortant qui dilue la conversion
- Urgence et rareté uniquement si vraies et datées ; sinon les retirer
- Message WhatsApp prérempli avec offre, prix et zone choisie par le visiteur
- UTM conservés jusqu'au message pour savoir quelle publicité a vendu

## Stack recommandée
Page statique Astro/Next.js ou HTML unique, poids cible sous 600 Ko, vidéo hébergée en poster + lecture au clic, jamais d'autoplay lourd.

## Tests spécifiques

- [ ] Le prix et le CTA sont visibles sur le premier écran mobile 360x640
- [ ] Le message WhatsApp contient offre, prix exact et zone de livraison
- [ ] Aucun compte à rebours ne repart à zéro au rechargement s'il est affiché
- [ ] Test 3G lente : texte et prix lisibles avant le chargement des images

## Prérequis et prix honnêtes
Gratuit hors domaine et budget publicité. Aucun paiement en ligne requis. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

