---
name: builder-multiagent-roles-orchestration
description: "Use when: coordonner des agents spécialisés (Coding, Design, Mobile, Game, Research, Testing, Git) pour construire une app depuis un prompt, décider qui fait quoi et dans quel ordre. Not for: un correctif isolé sur un seul fichier, ni le choix d'un framework d'agents autonome en production (LangGraph/CrewAI)."
---

# Builder IA — orchestration multi-agents par rôles

Reproduit, avec nos outils (Muse, Next.js, Vercel, Neon), le principe d'orchestration des builders IA type Lovable/Bolt/Biela : un orchestrateur décompose, des spécialistes exécutent, un vérificateur tranche. Aucun compte ni paiement requis pour la méthode ; les déploiements Vercel/Neon exigent leurs comptes respectifs (niveaux gratuits à quotas, vérifier les limites du moment).

## Rôles et périmètres exclusifs

| Agent | Possède | Ne touche jamais | Livrable |
|---|---|---|---|
| Orchestrateur | découpage, ordre, arbitrage, rapport | le code détaillé | plan + état d'avancement |
| Research | faits vérifiés, prix, contraintes pays | les choix de design | note sourcée datée |
| Design | écrans, tokens, états vide/chargement/erreur | schéma de données, paiements | maquette + règles visuelles |
| Coding (web) | routes, composants, API, formulaires | décisions produit non validées | code qui compile |
| Mobile | navigation tactile, hors-ligne, permissions OS | logique métier dupliquée | écrans mobiles testés |
| Game | boucle de jeu, niveaux, sauvegarde locale | auth/paiement sauf demande | prototype jouable |
| Testing | reproduction, captures, critères d'acceptation | corriger en silence | rapport défauts/preuves |
| Git | branches, commits atomiques, retour arrière | réécrire l'historique partagé | historique lisible |

## Ordre de passage par défaut

1. Research seulement si un fait externe bloque (prix, éligibilité pays, API) ; sinon sauter.
2. Orchestrateur produit la carte d'architecture et la fait valider (voir builder-architecture-map-before-generation).
3. Design fige écrans et états avant que Coding écrive les composants.
4. Coding implémente une tranche verticale complète (écran + données + règle), pas toutes les couches d'un coup.
5. Testing vérifie sur téléphone, tablette et ordinateur ; Git commit seulement après preuve.
6. Mobile/Game ne démarrent qu'après le parcours web ou le prototype validé, pour ne pas dupliquer une logique instable.

## Règles d'orchestration

- Un seul agent possède un fichier à la fois ; deux agents sur le même fichier = conflit garanti.
- L'orchestrateur ne code pas : il relit les livrables, compare au brief, relance ou arrête.
- Chaque agent reçoit : objectif, fichiers autorisés, interdits, critère de fin, format de rapport.
- Budget temps/tokens par agent annoncé avant lancement ; dépassement = arrêt et rapport, pas de boucle.
- Aucun agent ne publie, paie, envoie de message ou crée de compte sans validation explicite de l'utilisateur.

## Exemple — boutique [boulangerie]

Research vérifie catalogue et prix FCFA réels ; Design impose zéro débordement de texte et bouton retour partout ; Coding monte panier + commande WhatsApp ; Testing mesure fluidité et débordements sur mobile ; Git commit « feat: panier » seulement après captures conformes.

## Critères de réussite

- Chaque livrable est attribuable à un rôle et vérifiable sans relire toute la conversation.
- Aucun fichier modifié par deux agents dans la même tranche.
- Le rapport final distingue : fait et prouvé, fait non prouvé, bloqué et pourquoi.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la répartition des rôles entre agents ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la répartition des rôles entre agents de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la répartition des rôles entre agents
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
