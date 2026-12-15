---
name: ecole-formation-inscription-en-ligne
description: "École/centre de formation : inscription en ligne. Use when une école, un centre de formation ou un concours reçoit des candidatures en ligne avec pièces, frais d'inscription Mobile Money et suivi de dossier. Not for un LMS de cours en ligne, la gestion complète des notes officielles, ou collecter des pièces sensibles sans protection."
---

# École/centre de formation : inscription en ligne

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une école, un centre de formation ou un concours reçoit des candidatures en ligne avec pièces, frais d'inscription Mobile Money et suivi de dossier.
- **Not for :** un LMS de cours en ligne, la gestion complète des notes officielles, ou collecter des pièces sensibles sans protection.

## Écrans à construire

1. Offres : filières, niveaux, frais FCFA détaillés, dates limites réelles
2. Candidature : formulaire progressif, sauvegarde, envoi de pièces depuis téléphone
3. Paiement des frais : Mobile Money, reçu, référence de dossier unique
4. Suivi candidat : statut, pièces manquantes, convocation téléchargeable
5. Admin : tri, validation, export des admis, messages groupés

## Données

- `formation(id, nom, niveau, frais_fcfa, places, date_limite)`
- `candidature(id, reference, formation_id, candidat, telephone, statut, pieces[])`
- `piece(id, candidature_id, type, url, statut verification)`
- `paiement(id, reference, montant, statut)`

## Règles spécifiques

- Référence de dossier unique communiquée au candidat et sur le reçu
- Pièces visibles uniquement par les agents autorisés, liens expirants
- Places limitées : clôture automatique à quota ou date, liste d'attente explicite
- Aucune admission promise par le seul paiement des frais de dossier

## Stack recommandée
Next.js + PostgreSQL + stockage de fichiers privé + agrégateur Mobile Money ; formulaires lisibles et reprenables.

## Tests spécifiques

- [ ] Déposer une candidature complète avec pièces depuis un téléphone en moins de 10 minutes
- [ ] Payer les frais rattache le reçu à la bonne référence sans saisie manuelle
- [ ] Un dossier incomplet liste exactement les pièces manquantes
- [ ] Export admin des candidats correspond aux statuts affichés

## Prérequis et prix honnêtes
Agrégateur et stockage au-delà du gratuit = payant. Vérification des pièces reste humaine. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

