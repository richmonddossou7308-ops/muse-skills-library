---
name: portfolio-createur-vendeur-whatsapp
description: "Portfolio créateur/vendeur qui vend sur WhatsApp. Use when un créateur, photographe, vidéaste, artisan ou vendeur au Bénin veut un portfolio mobile qui transforme les visites en conversations WhatsApp qualifiées, avec ses vraies réalisations et ses tarifs en FCFA. Not for un CV étudiant (portfolio-page), un portfolio développeur pour recruteurs (interactive-portfolio), ou inventer des réalisations, avis ou prix non fournis."
---

# Portfolio créateur/vendeur qui vend sur WhatsApp

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un créateur, photographe, vidéaste, artisan ou vendeur au Bénin veut un portfolio mobile qui transforme les visites en conversations WhatsApp qualifiées, avec ses vraies réalisations et ses tarifs en FCFA.
- **Not for :** un CV étudiant (portfolio-page), un portfolio développeur pour recruteurs (interactive-portfolio), ou inventer des réalisations, avis ou prix non fournis.

## Écrans à construire

1. Accueil : photo réelle, métier en une phrase, ville desservie, bouton WhatsApp fixe en bas sur mobile
2. Réalisations : grille filtrable par type de prestation, chaque carte ouvre une étude courte avant/après ou galerie
3. Prestations et tarifs : formules en FCFA avec ce qui est inclus, délai, acompte éventuel
4. Preuves : avis clients réels datés, logos seulement si accord, chiffres vérifiables
5. Contact : formulaire court qui compose un message WhatsApp prérempli, plus appel direct

## Données

- `profil(nom, métier, ville, photo, whatsapp, horaires)`
- `realisation(titre, categorie, medias[], description, resultat, date)`
- `prestation(nom, prix_fcfa, inclus[], delai, acompte)`
- `avis(auteur, texte, date, source, consentement)`

## Règles spécifiques

- Chaque bouton WhatsApp envoie un message prérempli nommant la prestation ou la réalisation regardée, jamais un message vide
- Aucune réalisation fictive : sans média réel, la section disparaît au lieu d'afficher une image générique
- Prix affichés en FCFA entiers, format 15 000 F, jamais de conversion dollar
- Le premier écran dit qui, quoi, où et le prix d'appel en moins de cinq secondes

## Stack recommandée
Astro ou Next.js statique + images WebP compressées ; hébergement gratuit type Vercel/Netlify ; aucun backend nécessaire, WhatsApp via liens wa.me.

## Tests spécifiques

- [ ] Sur 360 px, bouton WhatsApp visible sans scroll et aucun texte ne déborde de sa carte
- [ ] Cliquer une prestation ouvre WhatsApp avec le bon nom et le bon prix dans le message
- [ ] Page d'accueil sous 800 Ko images incluses, LCP sous 2,5 s en 4G lente simulée
- [ ] Retour arrière depuis une réalisation restaure le filtre et la position de scroll

## Prérequis et prix honnêtes
Gratuit hors domaine personnalisé (payant, optionnel). Aucun compte requis pour wa.me. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

