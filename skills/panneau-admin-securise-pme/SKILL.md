---
name: panneau-admin-securise-pme
description: "Panneau admin sécurisé pour PME. Use when une PME a besoin d'un back-office sûr : connexion, rôles, journal d'audit, sauvegarde, pour gérer contenus, commandes ou clients sans exposer les données. Not for un dashboard d'observabilité Grafana (dashboard-builder), l'administration système Linux, ou un admin sans authentification réelle."
---

# Panneau admin sécurisé pour PME

Skill originale créée pour le contexte béninois (FCFA, WhatsApp, Mobile Money, mobile-first, connexions lentes), dans l'esprit des sites éditoriaux et de services type Biela, sans copier aucun contenu propriétaire.

## Quand l'utiliser / quand ne pas l'utiliser

- **Use when :** une PME a besoin d'un back-office sûr : connexion, rôles, journal d'audit, sauvegarde, pour gérer contenus, commandes ou clients sans exposer les données.
- **Not for :** un dashboard d'observabilité Grafana (dashboard-builder), l'administration système Linux, ou un admin sans authentification réelle.

## Écrans à construire

1. Connexion : e-mail/mot de passe fort, verrouillage après échecs, session expirante
2. Tableau de bord : chiffres du jour, alertes, actions fréquentes
3. Gestion : listes cherchables, fiche détail, retour arrière partout, confirmation des suppressions
4. Utilisateurs et rôles : admin, gestionnaire, lecture seule, invitation par lien expirant
5. Journal : qui a fait quoi et quand, export, restauration de sauvegarde

## Données

- `utilisateur(id, nom, email, hash_mot_de_passe, role, actif)`
- `session(id, utilisateur_id, expire_le, appareil)`
- `audit(id, utilisateur_id, action, cible, avant, apres, date)`
- `sauvegarde(id, date, taille, emplacement)`

## Règles spécifiques

- Mots de passe hachés avec algorithme moderne, jamais en clair, jamais dans les journaux
- Moindre privilège : lecture seule ne voit ni boutons d'action ni données sensibles
- Suppression douce avec corbeille et restauration, purge seulement par admin
- Secrets hors du code, accès base restreint, HTTPS partout, en-têtes de sécurité

## Stack recommandée
Next.js + PostgreSQL + authentification éprouvée (bibliothèque maintenue) ; sauvegardes automatiques testées ; hébergement avec HTTPS.

## Tests spécifiques

- [ ] Un compte lecture seule ne peut ni modifier ni exporter, même en forgeant l'URL
- [ ] Après 5 échecs de connexion, le compte est temporairement verrouillé
- [ ] Restaurer la sauvegarde de la veille sur un environnement de test fonctionne
- [ ] Chaque panneau a un retour arrière visible et le texte saisi reste lisible

## Prérequis et prix honnêtes
Niveaux gratuits limités ; sauvegardes et base au-delà = payant. Audit de sécurité externe non inclus. Aucun compte ni paiement ne doit être engagé sans accord explicite du propriétaire ; annoncer les limites des niveaux gratuits avant de construire dessus.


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

