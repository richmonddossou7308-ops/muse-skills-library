---
name: ai-generated-code-review-gate
description: "Use when: relire le code produit par un builder IA (Biela, Lovable, Bolt ou équivalent) avant de le brancher à de vrais utilisateurs, de vraies données ou un vrai paiement. Not for: la revue générique d'une pull request humaine (voir code-review) ni l'analyse statique seule (voir codacy-predeploy-quality-gate)."
---

# Revue du code généré par IA avant usage réel

Un builder IA produit du code qui *semble* fini : écrans polis, démo fluide, mais logique métier inventée, contrôles absents et raccourcis invisibles. Cette skill est la porte de revue humaine et outillée entre la génération et l'usage réel. Règle d'or : rien de généré ne touche un utilisateur réel, une base réelle ou de l'argent réel sans passer cette porte.

## 1. Inventaire avant lecture

- Exporter le code complet (Git ou archive) et travailler sur cette copie, jamais seulement dans la preview du builder.
- Lister : routes/pages, tables et migrations, variables d'environnement attendues, services tiers appelés, jobs/crons, webhooks.
- Repérer ce que le prompt n'a jamais demandé mais que le code contient : pages admin cachées, endpoints de debug, données de démonstration, comptes de test.
- Noter la stack réelle (framework, ORM, auth, hébergement) : elle décide des contrôles à appliquer.

## 2. Lecture ciblée des zones à risque

- Authentification et sessions : qui peut se connecter, réinitialiser, usurper ?
- Autorisation : chaque endpoint vérifie-t-il le rôle et la propriété de la ressource côté serveur, pas seulement dans l'interface ?
- Entrées utilisateur : validation serveur, taille maximale, types de fichiers, injection SQL/NoSQL, XSS stocké.
- Argent : montants calculés côté serveur, jamais acceptés depuis le navigateur ; idempotence des paiements.
- Secrets : aucune clé dans le code, les logs, les messages d'erreur ou l'historique Git (voir ai-builder-secrets-vault-hygiene).

## 3. Chasse aux défauts typiques des builders

- Fonctions factices : boutons qui affichent un succès sans rien enregistrer, formulaires qui ne persistent pas.
- Données inventées : prix, contacts, dates, statistiques codés en dur présentés comme réels — à retirer ou brancher.
- Gestion d'erreurs absente : écrans blancs, promesses non rattrapées, aucune voie de retour pour l'utilisateur.
- Duplication et code mort : trois implémentations du même écran, imports inutilisés, dépendances fantômes.
- Contournements de sécurité commentés dans le code : vérifications désactivées « temporairement », CORS ouvert à tous.

## 4. Vérification par l'exécution

- Lancer build et typecheck en local : un build qui échoue disqualifie la livraison.
- Parcourir chaque parcours critique avec un compte de test par rôle (voir ai-builder-critical-flows-audit).
- Tester les cas limites : champ vide, très long texte, double clic, retour arrière, session expirée, réseau coupé.
- Comparer le comportement observé à la demande d'origine, écran par écran.

## 5. Verdict et trace

- Classer chaque constat : bloquant (sécurité, argent, données), majeur (parcours cassé), mineur (cosmétique).
- Un seul bloquant = pas de mise en production, même si la démo est belle.
- Écrire le verdict daté avec la liste des correctifs exigés ; re-relire après correction, pas avant promesse.
- Garder l'export relu comme référence : toute régénération repasse la porte.

## Porte de sortie (checklist)

- [ ] Code exporté et inventorié
- [ ] Zones auth/permissions/argent/secrets relues côté serveur
- [ ] Aucune donnée inventée présentée comme réelle
- [ ] Build + parcours critiques exécutés
- [ ] Verdict écrit, bloquants à zéro

## Pièges à éviter

- Confondre preview jolie et code sain.
- Relire seulement le front-end.
- Accepter un correctif promis sans relecture.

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
