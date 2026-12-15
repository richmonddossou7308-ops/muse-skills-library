---
name: generated-app-data-privacy-backup-export
description: "Use when: protéger les données d'une app générée : minimisation, sauvegarde testée, export complet et plan de sortie du builder ou de l'hébergeur. Not for: la conformité juridique complète (RGPD ou loi locale) qui exige un conseil dédié."
---

# Données, sauvegarde et sortie d'une app générée

Une app générée accumule vite de vraies données : clients, commandes, messages. Sans sauvegarde testée ni export, un compte fermé ou une régénération malheureuse efface l'activité. Cette skill rend les données récupérables et l'app portable.

## 1. Minimisation et accès

- Ne collecter que le nécessaire ; chaque champ personnel a une raison écrite.
- Accès aux données par rôle seulement (voir matrice des rôles et audit RLS) ; exports journalisés.
- Durées de conservation définies : comptes inactifs, journaux, pièces jointes.
- Suppression de compte réelle, avec ce qui est conservé pour obligations comptables expliqué.

## 2. Sauvegarde testée

- Sauvegardes automatiques de la base (Supabase, Neon ou hébergeur) avec rétention connue.
- Restauration testée sur un environnement séparé : une sauvegarde jamais restaurée n'existe pas.
- Fichiers et images sauvegardés aussi, pas seulement les tables.
- Export périodique hors plateforme, conservé par le propriétaire.

## 3. Portabilité et sortie

- Code exporté et déployable ailleurs, variables d'environnement documentées par leurs noms.
- Schéma de base et migrations dans le dépôt ; données exportables en formats ouverts.
- Domaines et comptes tiers au nom du propriétaire, pas du prestataire ni du builder.
- Plan de sortie écrit : délais, coûts, ce qui se passe à la fin d'abonnement du builder.

## 4. Incident

- Qui est prévenu, en combien de temps, avec quelles informations.
- Gel des écritures, restauration, vérification des parcours critiques avant réouverture.
- Compte rendu daté et correctifs ; pas de reprise silencieuse.

## Porte de sortie (checklist)

- [ ] Collecte minimisée et justifiée
- [ ] Restauration testée
- [ ] Export hors plateforme
- [ ] Plan de sortie écrit

## Pièges à éviter

- Sauvegarde activée jamais restaurée.
- Données prisonnières du builder.
- Comptes tiers au nom du prestataire.

## Contexte maison

- Utilisateur : [nom] [nom] (Bénin) ; apps clients et concours, Next.js, Neon/Supabase, SASPay/Flutterwave en FCFA.
- Règles : fluide premium, zéro débordement de texte, retour possible partout, mobile-first, aucun filigrane promis sans vérification.
- Honnêteté : prix, quotas et limites vérifiés sur la source officielle et datés ; aucun paiement, compte ou clé créé sans accord explicite ; jamais plusieurs comptes gratuits.

## Procédure pas à pas

1. Définir le périmètre exact avant de commencer : quelle app, quel environnement, quelles données, quel niveau d'accès.
2. Rassembler les preuves existantes : export du code, captures, journaux, rapports précédents datés.
3. Appliquer les contrôles de cette skill dans l'ordre, du plus risqué au plus cosmétique.
4. Noter chaque constat avec son emplacement précis (écran, fichier, table ou parcours) et sa gravité.
5. Corriger ou faire corriger, puis rejouer le contrôle qui a échoué, pas seulement relire la promesse.
6. Clore par un verdict écrit : conforme, conforme avec réserves datées, ou bloqué avec raisons.

## Rapport de livraison attendu

- Périmètre et date du contrôle, version du code ou de l'app examinée.
- Constats classés bloquant / majeur / mineur, chacun avec preuve observable.
- Corrections appliquées et résultat du re-contrôle pour chaque constat.
- Réserves restantes assumées, avec échéance et responsable.
- Décision finale explicite : déployer, déployer avec réserves, ou ne pas déployer.

## Quand escalader à l'utilisateur

- Un constat touche l'argent réel, les données personnelles ou les accès admin.
- La correction exige un paiement, un nouveau compte, une clé ou un changement de plan.
- Le builder impose une limite (quota, modèle, déploiement) qui empêche de finir proprement.
- Deux options valables s'opposent (coût contre qualité, vitesse contre sécurité) : présenter les deux chiffrées.
- Le doute subsiste sur la propriété du code, un filigrane ou une clause des CGU avant usage commercial.
