---
name: supabase-rls-audit-generated-apps
description: "Use when: vérifier que les tables Supabase d'une app générée par IA ne sont pas lisibles ou modifiables par n'importe qui, et que les politiques RLS correspondent aux rôles réels. Not for: l'écriture de politiques RLS génériques de zéro (voir supabase-rls-policies) ni l'auth Supabase seule (voir nextjs-supabase-auth)."
---

# Audit RLS Supabase d'une app générée

Le défaut le plus fréquent des apps générées avec Supabase : RLS désactivé, ou activé avec une politique permissive qui laisse tout passer. La clé anon étant publique, une table sans politique stricte est une base ouverte sur Internet. Cette skill audite table par table, rôle par rôle.

## 1. État des lieux

- Lister toutes les tables du schéma public et, pour chacune, si RLS est activé.
- Lister les politiques existantes : opération (select/insert/update/delete), rôle visé, condition.
- Repérer les politiques trop larges : condition toujours vraie, accès anon en écriture, absence de filtre par propriétaire.
- Vérifier les vues et fonctions : elles peuvent contourner RLS si mal configurées.

## 2. Matrice attendue par rôle

- Pour chaque table, écrire qui doit pouvoir lire, créer, modifier, supprimer : visiteur, membre, propriétaire, admin, serveur uniquement.
- Données personnelles (profils, commandes, messages) : propriétaire et admin, jamais les autres membres.
- Catalogue public (produits, articles publiés) : lecture publique, écriture admin.
- Tables internes (paiements, journaux, réglages) : aucun accès client direct, serveur uniquement.

## 3. Tests d'intrusion simples

- Avec la seule clé anon, tenter de lire chaque table sensible : le résultat doit être vide ou refusé.
- Connecté comme membre A, tenter de lire et modifier les lignes du membre B en devinant ou changeant l'identifiant.
- Tenter d'insérer une ligne au nom d'un autre utilisateur, et de se promouvoir admin en modifiant son propre profil.
- Vérifier le stockage de fichiers : buckets publics/privés et politiques associées.

## 4. Corrections types

- Activer RLS sur toute table exposée, puis écrire des politiques minimales par opération et par rôle.
- Conditionner par l'identité authentifiée et la propriété de la ligne, pas par un champ envoyé par le client.
- Réserver la clé service_role au serveur pour les opérations privilégiées, jamais au navigateur.
- Après correction, rejouer les tests d'intrusion et les parcours critiques : les deux doivent passer.

## 5. Vigilance continue

- Toute nouvelle table générée par le builder repasse l'audit : RLS activé par défaut dans le prompt de génération.
- Exporter les politiques dans le dépôt (migrations) pour revue et restauration.
- Neon/Postgres hors Supabase : même logique, rôles et privilèges minimaux par table.

## Porte de sortie (checklist)

- [ ] RLS activé partout où exposé
- [ ] Matrice rôle × table écrite
- [ ] Tests anon et membre B refusés
- [ ] Politiques versionnées

## Pièges à éviter

- RLS activé mais politique permissive = fausse sécurité.
- Tester seulement connecté en admin.
- Oublier buckets de fichiers et vues.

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
