---
name: gestion-classe-enseignant-registres-presence
description: "Use when: education school student classroom lesson learning exam — enseignant école gérer liste élèves roster classe, présence QR personnel et élèves, registres notes de classe, demandes de congé, suivi administratif quotidien. Not for: surveillance biométrique, diffusion publique données mineurs, ni décision disciplinaire automatique."
---

# Gestion de classe enseignant registres et présence

Le registre fiable d'abord : qui est là, qui est absent, qui a demandé quoi, sans exposer les données des élèves.

## Entrées et fonctions

1. Roster : identifiant interne, nom, classe, contacts autorisés seulement, dédoublonnage et historique des changements.
2. Présence QR personnel et élèves : code individuel non devinable, horodatage, anti-partage raisonnable, alternative manuelle en cas d'échec, aucune géolocalisation par défaut.
3. Registre classe et notes : saisie par évaluation, moyennes recalculées, corrections tracées, aucun arrondi caché.
4. Congé : demande, motif catégorie sans détail sensible, période, remplaçant, statut validation.

## Garde-fous données et validation

- Données de mineurs : minimisation stricte, seules les données nécessaires à la tâche, consentement et base légale selon l'établissement, accès limité aux personnes autorisées, jamais de diffusion publique de listes, notes, santé ou présence.
- Toute sortie touchant un élève, une note, un certificat, une notification ou une décision passe par validation humaine de l'enseignant ou de l'administration avant envoi ou signature.
- Aucun diagnostic de santé, aucune prédiction de notes ou de comportement présentée comme certaine, aucune sanction automatique.
- Journaliser source des données, date, auteur de la validation et corrections ; conserver les originaux inchangés.

## Déroulé

1. Confirmer établissement, classe, période, format de sortie et données autorisées.
2. Vérifier complétude et cohérence des entrées, signaler manquants sans inventer.
3. Produire brouillon structuré avec totaux et contrôles croisés.
4. Validation humaine, corrections, puis export final daté.
5. Archiver selon règles de l'établissement, accès restreint.

## Contrôle qualité

- Totaux, dates, noms et identifiants revérifiés contre la source.
- Aucune donnée inventée : manquants listés explicitement.
- Sortie lisible imprimée et à l'écran, version datée.
- Validation humaine avant envoi, signature ou décision.

## Spécification système de gestion de classe (285, doublon unique fusionné)

Spécification originale à rattacher aux familles éducation, sans copier le produit payant source, liens non cliqués : 1 dashboard analytique agrégé sans exposition individuelle inutile, 2 profils élèves et personnel accès par rôle, 3 présence QR, 4 santé accès très restreint sans diagnostic, 5 outils pédagogiques, 6 coefficients et barèmes versionnés, 7 relevés de notes recalculés, 8 résultats et bulletins validés, 9 présence et absences justifiées, 10 rapports et plans, 11 annonces ciblées destinataires autorisés, 12 réglages messagerie et sauvegarde, 13 assistant IA enseignant seulement sur données autorisées avec validation humaine, 14 feedback utilisateurs tracé. Sécurité : rôles moindre privilège, journal d'audit, sauvegarde chiffrée et restauration testée, consentement, notifications minimales, export et suppression selon règles établissement, données mineurs jamais publiques.

Variante accès groupe collège lycée (290) : accès groupe IA gestion classe paramétré par établissement et niveau, lien source non cliqué, adhésion validée par enseignant, rôles et audit identiques à la spécification 285.
