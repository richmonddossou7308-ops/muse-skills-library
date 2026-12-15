---
name: plateforme-cours-mobile-money
description: "Plateforme de cours avec paiement Mobile Money. Use when un formateur au Bénin vend des cours en ligne payés par Mobile Money/SASPay, avec accès après paiement, progression et certificats simples. Not for concevoir le contenu pédagogique d'un cours, une école complète avec notes officielles, ou encaisser sans agrégateur déclaré."
---

# Plateforme de cours avec paiement Mobile Money

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** un formateur au Bénin vend des cours en ligne payés par Mobile Money/SASPay, avec accès après paiement, progression et certificats simples.
- **Not for :** concevoir le contenu pédagogique d'un cours, une école complète avec notes officielles, ou encaisser sans agrégateur déclaré.

## Écrans à construire

1. Catalogue : cours par niveau, prix FCFA, programme visible avant achat, leçon gratuite d'essai
2. Page cours : chapitres, durée, prérequis, formateur réel, avis vérifiés d'acheteurs
3. Paiement : Mobile Money via agrégateur, récapitulatif, reçu téléchargeable
4. Espace apprenant : mes cours, reprise là où on s'était arrêté, progression par leçon
5. Admin formateur : ventes, apprenants, remboursement, codes promo

## Données

- `cours(id, titre, prix_fcfa, niveau, statut)`
- `chapitre(id, cours_id, ordre, titre)`
- `lecon(id, chapitre_id, type video|texte|quiz, duree, gratuite)`
- `inscription(id, apprenant, cours_id, paiement_id, acces_depuis)`
- `progression(apprenant, lecon_id, terminee_le, position_secondes)`
- `paiement(id, reference, montant, statut, operateur)`

## Règles spécifiques

- Accès débloqué uniquement sur confirmation serveur du paiement, jamais sur le seul retour navigateur
- Vidéos en streaming adaptatif ou téléchargeables en basse résolution pour connexions lentes
- Reprise de lecture exacte et progression synchronisée, utilisable hors ligne si PWA
- Remboursement = révocation d'accès tracée, jamais de suppression silencieuse de l'historique

## Stack recommandée
Next.js + PostgreSQL + agrégateur Mobile Money (SASPay ou équivalent, compte marchand requis) + hébergement vidéo adaptatif ; quiz et certificats PDF côté serveur.

## Tests spécifiques

- [ ] Payer un cours de test débloque l'accès en moins d'une minute et envoie un reçu
- [ ] Un paiement échoué ou abandonné ne donne aucun accès
- [ ] Reprendre une leçon à la seconde près après reconnexion sur un autre téléphone
- [ ] Le catalogue reste utilisable en 3G : affiches légères, aucune vidéo en autoplay

## Prérequis et prix honnêtes
Agrégateur : frais par transaction et compte marchand obligatoires. Hébergement vidéo au-delà du gratuit = payant. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

