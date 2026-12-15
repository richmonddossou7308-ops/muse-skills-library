---
name: builder-generation-failure-recovery
description: "Use when: une génération d'app échoue, boucle, casse ce qui marchait ou produit un résultat inutilisable, et qu'il faut reprendre proprement sans brûler les crédits. Not for: le débogage fin d'un bug applicatif précis déjà reproduit."
---

# Builder IA — reprise après échec de génération

La pire réaction à un échec de génération est de redemander la même chose plus fort. Cette skill impose diagnostic, retour au point sain et reformulation plus petite.

## Classer l'échec

| Symptôme | Cause probable | Reprise |
|---|---|---|
| Erreur de build immédiate | dépendance ou syntaxe | corriger la première erreur seulement, relancer |
| Écran blanc / route introuvable | correspondance écran-route cassée | vérifier la table (builder-screen-route-data-mapping) |
| Le builder refait tout à chaque message | demande trop large ou contexte perdu | revenir au point sain, un changement par message |
| Résultat joli mais faux (prix, rôles) | brief ambigu deviné | corriger le brief, pas seulement l'écran |
| Boucle de corrections sans progrès | cause racine non identifiée | arrêter, diagnostiquer en mode plan/lecture |

## Procédure de reprise

1. **Stopper** après deux échecs sur la même demande ; noter le message exact et l'erreur exacte.
2. **Revenir au dernier point sain** (commit, version, sauvegarde) et vérifier qu'il fonctionne encore.
3. **Diagnostiquer en lecture seule** : quel fichier, quelle règle, quelle donnée casse ; formuler une hypothèse unique.
4. **Reformuler plus petit** : la moitié du changement, périmètre nommé, interdits explicites.
5. **Vérifier** le parcours principal avant de continuer la file de suivis.
6. Consigner cause et reprise dans le journal du projet pour ne pas reboucler la semaine suivante.

## Protéger crédits et budget

- Les builders hébergés facturent messages, tokens ou workspace : un échec en boucle coûte réel. Annoncer le coût estimé d'une reprise avant de la lancer.
- Ne jamais créer plusieurs comptes gratuits pour contourner un quota : violation des conditions des services et risque de résiliation.
- Quand le gratuit est épuisé, basculer vers nos outils (Next.js local, Vercel, Neon) plutôt que payer sans accord explicite de l'utilisateur.

## Quand abandonner la génération

Si la structure générée contredit la carte d'architecture validée (mauvaises entités, rôles inversés), repartir d'une génération propre avec un brief corrigé coûte moins que rafistoler. Le décider avec l'utilisateur, preuves à l'appui.

## Critères de réussite

- Reprise depuis un point sain prouvé, cause consignée, demande reformulée plus petite.
- Aucun crédit brûlé en boucle, aucun compte de contournement créé.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la reprise après échec ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la reprise après échec de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la reprise après échec
Fait et prouvé : <résultat + preuve>
Fait non prouvé : <ce qui reste à vérifier et comment>
Décisions consignées : <liste courte datée>
Bloqué : <cause exacte, ou « rien »>
Prochaine tranche proposée : <une seule, avec son critère de fin>
```

Ce rapport tient en dix lignes maximum ; il remplace les longs résumés qui noient les décisions importantes.

## Voir aussi

- builder-prompt-brief-six-points, builder-architecture-map-before-generation, builder-one-change-per-message, builder-mvp-slicing-iterations (même vague, à combiner selon l'étape).
- biela-dev-app-builder pour le SaaS hébergé Biela.dev (compte et tokens, pas d'installation locale) ; app-builder et multi-agent-patterns pour l'orchestration générique déjà présente.
