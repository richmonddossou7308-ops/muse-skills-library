---
name: codacy-predeploy-quality-gate
description: "Use when: utiliser Codacy local installé sur cette machine comme porte qualité chiffrée avant déploiement d'une app générée ou d'un site Next.js, avec seuils et triage des constats. Not for: l'installation et les commandes de base de Codacy (voir codacy-local-analysis) ni le tableau de bord cloud payant (voir codacy-cloud-review)."
---

# Porte qualité Codacy avant déploiement

Codacy local est gratuit, sans compte, et déjà installé : ~/workspace/tools/codacy/bin/codacy-analysis. Cette skill en fait une porte de décision : seuils explicites, triage par gravité, et interdiction de déployer avec des constats bloquants non traités.

## 1. Lancer l'analyse

- Dans le dépôt exporté : init une fois, puis analyze avec un chemin explicite (sans chemin, aucun fichier analysé — mesuré sur cette machine).
- Limiter le parallélisme sur cette VM (mémoire partagée) ; cibler les fichiers modifiés pour les runs fréquents, analyse complète avant déploiement.
- Sortie JSON ou SARIF conservée avec la date et le commit analysé.

## 2. Seuils de porte

- Bloquant : secret en dur, injection, faille d'authentification, dépendance critique vulnérable. Zéro toléré.
- Majeur : complexité excessive sur les parcours critiques, duplications dans la logique argent/permissions. Corrigé ou justifié par écrit.
- Mineur : style, nommage. Regroupé, jamais bloquant seul, jamais ignoré en masse sans lecture.
- Comparer au run précédent : la porte juge aussi la régression, pas seulement l'absolu.

## 3. Triage honnête

- Lire chaque constat bloquant/majeur dans le code : vrai positif, faux positif motivé, ou dette acceptée datée.
- Les corrections automatiques ne s'appliquent qu'aux cas sûrs, puis analyse relancée.
- Ne pas exclure un dossier entier pour faire taire l'outil ; exclure un motif précis avec raison écrite.
- Le code généré régénéré repasse la porte : un ancien feu vert ne couvre pas un nouveau code.

## 4. Articulation avec le reste

- Codacy ne voit ni RLS, ni matrice de rôles, ni parcours métier : combiner avec revue du code généré, audit RLS et smoke tests.
- Aucun upload de résultats ni init distant sans décision explicite : l'analyse locale ne demande ni compte ni clé.
- Verdict de porte écrit dans le rapport de livraison : commit, constats par gravité, décisions.

## Porte de sortie (checklist)

- [ ] Analyse complète sur le commit à déployer
- [ ] Zéro bloquant
- [ ] Majeurs corrigés ou justifiés par écrit
- [ ] Verdict daté conservé

## Pièges à éviter

- Déployer sur un ancien rapport.
- Exclure des dossiers pour verdir.
- Confondre analyse statique et sécurité métier.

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
