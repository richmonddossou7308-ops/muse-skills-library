---
name: choix-ci-cd-devops-gratuit-benin
description: "Use when: choosing a free CI platform from Benin with no card (GitHub Actions vs Buildkite vs Depot vs RWX), estimating minutes, or deciding if a paid runner is worth it. Not for: writing the workflow itself (github-actions, ci-pipelines) or securing it (gha-security-review)."
---

# Choisir sa CI gratuite au Bénin

Skill originale, chiffres relus le 14 décembre 2026 sur les pages
tarifaires officielles et leurs relectures datées. Les quotas
changent : revérifier le jour du choix, ne jamais promettre un
quota lu ici comme éternel.

## Verdict par défaut

Pour un développeur solo ou une petite équipe au Bénin, sans carte
bancaire internationale : **GitHub Actions d'abord, presque
toujours.** Les plateformes spécialisées (Buildkite, Depot, RWX)
ne gagnent que sur un problème mesuré — lenteur, cache, monorepo —
pas sur le prix, car leur gratuit est plus petit ou inexistant.

## Les faits (déc. 2026)

| Plateforme | Gratuit durable | Piège |
|---|---|---|
| GitHub Actions, dépôt **public** | Runners standard gratuits, sans plafond de minutes | Code visible ; runners « larger » toujours payants |
| GitHub Actions, dépôt **privé** (plan Free) | 12 $/mois de calcul inclus ≈ 2 000 min Linux 2 cœurs ; cache 10 Go/dépôt | macOS dévore le quota (~10× Linux) ; au-delà, carte requise |
| Buildkite Free | 0 $ jusqu'à 5 utilisateurs, 10 jobs concurrents, 2 000 vCPU-min Linux hébergées/mois | Pro = 30 $/utilisateur actif/mois ; agents auto-hébergés = ta machine, ton électricité, ta connexion |
| Depot | **Aucun plan gratuit** : essai 7 jours, puis 20 $/mois (Developer, 1 utilisateur) | Excellent cache Docker/runners rapides, mais c'est un achat, pas un gratuit |
| RWX | 100 $ de crédit de départ, puis paiement à la seconde (~0,00007 $/vCPU/s) ; crédits OSS sur demande | Le crédit s'épuise : ce n'est pas un quota mensuel gratuit |

Self-hosted GitHub Actions : gratuit côté GitHub, mais au Bénin le
vrai coût est la machine allumée, le courant et la bande passante —
à réserver aux builds qui exigent du matériel local.

## Arbre de décision

1. Le code peut-il être public ? Oui → GitHub Actions public,
   terminé. Non → question 2.
2. Estimation honnête des minutes privées/mois (durée du job ×
   pushes × matrice) ≤ ~2 000 min Linux ? Oui → GitHub Actions
   Free, avec `concurrency` pour annuler les runs dépassés et un
   cache bien réglé. Non → question 3.
3. Le dépassement vient-il de builds Docker lents ou d'un monorepo ?
   - Docker/cache → Depot devient défendable **si** un moyen de
     paiement international existe ; sinon, optimiser le Dockerfile
     et le cache Actions d'abord (gratuit).
   - Pipelines dynamiques, agents sur ton infra, ≤ 5 personnes →
     Buildkite Free en complément, pas en remplacement aveugle.
   - Tests très parallèles et besoin de cache par tâche → tester
     RWX avec le crédit de 100 $, en mesurant le coût réel par run
     avant que le crédit ne fonde.
4. macOS/iOS indispensable (Tuist, builds Apple) ? C'est le poste
   le plus cher partout : minimiser les jobs macOS, faire le reste
   sur Linux, et ne jamais mettre la matrice complète sur macOS.

## Garde-fous Bénin / zéro carte

- Ne jamais activer un dépassement payant « au cas où » sans moyen
  de paiement vérifié : un compte bloqué en pleine livraison coûte
  plus cher qu'un pipeline lent.
- Un essai gratuit (Depot 7 jours, Buildkite 30 jours) n'est pas
  un plan : noter la date de fin et le plan B avant de brancher.
- Secrets : jamais dans le dépôt public qui rend la CI gratuite ;
  utiliser les secrets du dépôt et relire avec `gha-security-review`.
- Écrire le workflow : skill `github-actions` ; structure et
  signal de merge : `ci-pipelines` ; pipelines portables en code :
  `dagger`. Cette skill-ci ne fait que choisir.

## Sortie attendue

Un verdict en une phrase, le quota qui le justifie avec sa date de
lecture, l'estimation de minutes du projet, et le déclencheur
mesurable qui ferait changer de plateforme (ex. « si > 2 000 min
privées deux mois de suite »).
