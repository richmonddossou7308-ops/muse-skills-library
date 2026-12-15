# ECC — Une équipe d'agents gratuite dans Claude Code : planifier, construire, relire, sécuriser, tester

Source : guide System IA n° 276 « ECC : une équipe d'agents gratuite dans Claude Code » (Théo Herbette, vérifié le 25 nov. 2026). ECC (Everything Claude Code), projet open source d'Affaan Mustafa (janv. 2026, licence MIT, 310 000+ étoiles relevées le 25 nov. 2026).

**Attention : ECC est un plugin Claude Code, pas une skill Muse.** Il ne s'installe pas tel quel dans Muse. Cette skill retient la méthode, transposable en partie à ton travail avec Muse.

## Ce qu'est ECC

72 agents spécialisés, 328 skills, une centaine de commandes pour Claude Code. Une « équipe » : un agent qui planifie, des relecteurs pour chaque langage, un agent de sécurité, un agent de tests. Ce n'est pas un produit d'Anthropic : c'est le projet d'un développeur indépendant, lisible en entier sur GitHub avant d'installer.

## Prérequis

- Claude Code 2.1+ (payant — Pro 20 $/mois, 17 $ à l'année, relevés le 25 nov. 2026) et Git.
- ECC lui-même gratuit (MIT), sans compte. Une offre « Pro » payante existe pour les dépôts privés (prix non affiché).

## Installation (Claude Code uniquement)

Deux commandes, une seule fois, puis relancer Claude Code (ou `/reload-plugins`) :
- `/plugin marketplace add https://github.com/affaan-m/ECC`
- `/plugin install ecc@ecc`

Installer une seule fois : le plugin OU l'installateur guidé — les deux ensemble mettent les commandes en double.

## La méthode en 5 étapes

1. **Planifie d'abord** : l'agent **planner** découpe la fonction en étapes, liste les fichiers à toucher et les risques ; l'agent **architect** pour les gros choix (base de données, structure). On relit le plan, on corrige, puis seulement Claude code. Exemple : `/ecc:plan "Ajoute un formulaire de devis en ligne à mon site, avec un e-mail envoyé à chaque demande"`.
2. **Construis avec les tests d'abord** (skill tdd-workflow) : écrire les tests d'abord, puis le code qui les fait passer.
3. **Fais relire** (`/code-review`) : un relecteur qui repart de zéro et cherche ce qui casse, avec un agent dédié par langage (Python, TypeScript, Go, Rust, Java, PHP…).
4. **Sécurise** (`/security-scan`, agent security-reviewer) : chercher les failles les plus courantes — mots de passe ou clés laissés dans le code, injections, formulaires mal protégés (OWASP Top 10) — et proposer les corrections.
5. **Teste comme un visiteur** (skill e2e-testing) : cliquer, remplir, vérifier, recommencer jusqu'à ce que le parcours tienne — directement applicable au parcours d'inscription du concours et au paiement SASPay.

## Ce qui se transpose chez toi

- La méthode « planifier avant de coder » rejoint Superpowers déjà installé (questions → plan validé → petites tâches).
- tdd-workflow rejoint ta skill `test-driven-development`.
- `/code-review` et `/security-scan` complètent `claude-bughunter`.
- e2e-testing s'applique au parcours d'inscription du concours et au paiement SASPay.

## Limites

- ECC n'est pas fait par Anthropic. Comme tout plugin, il tourne avec les droits de l'utilisateur sur son ordinateur : lire ce que Claude Code annonce avant d'accepter l'installation.
- Un agent de sécurité réduit les risques, il ne remplace pas un audit pour une appli qui encaisse de l'argent ou garde des données de clients.
- Plus d'agents, c'est aussi plus d'usage : chaque relecture compte dans les limites du forfait Claude.
- Les chiffres (72 agents, 328 skills, 310 000 étoiles) datent du 25 nov. 2026 et ont pu changer.
- Aucun résultat client chiffré dans le guide. Le prix de l'offre ECC Pro et de la communauté System IA ne sont pas affichés — ne pas les inventer.
