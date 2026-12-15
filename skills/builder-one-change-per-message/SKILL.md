---
name: builder-one-change-per-message
description: "Use when: itérer sur une app générée par IA en demandant un seul changement vérifiable par message, avec périmètre et non-régression explicites. Not for: la génération initiale complète ni une refonte validée comme telle."
---

# Builder IA — un changement par message

C'est la règle d'itération commune aux builders sérieux : un message = un changement = une vérification. Elle rend chaque régression attribuable et chaque retour arrière simple.

## Anatomie du message

```text
Changement unique : <quoi, où exactement (écran/route/composant)>
Résultat attendu : <observable, mesurable si possible>
Ne touche pas à : <écrans, données, règles qui marchent déjà>
Vérifie : <parcours à tester + captures téléphone/ordinateur>
```
Exemple : « Sur /commande uniquement, le bouton d'envoi reste visible en bas sur mobile. Ne touche ni au catalogue ni au calcul du total. Vérifie avec un panier de 3 articles et capture mobile. »

## Découper une demande composite

« Ajoute le login, corrige l'en-tête et rends les prix modifiables » = trois messages, dans l'ordre : d'abord ce qui bloque l'usage, ensuite le visible, enfin le confort.
Si deux changements partagent le même fichier, les séquencer ; s'ils sont disjoints, ils peuvent partir en parallèle (builder-agent-parallel-arbitration).

## Après chaque message

1. Vérifier le résultat attendu dans l'app réelle, pas dans le résumé du builder.
2. Contrôler la non-régression sur le parcours principal (une minute, toujours le même).
3. Commit ou point de restauration avant le message suivant ; noter ce qui a changé en une ligne.
4. Si le changement échoue deux fois de suite, changer de stratégie : voir builder-generation-failure-recovery.

## Formulations qui évitent les dégâts

- Nommer l'écran et l'élément (« le bouton Commander de la carte produit ») plutôt que « les boutons ».
- Dire ce qui doit rester identique : prix, textes validés, ordre des écrans, règles de paiement.
- Interdire explicitement les ajouts non demandés : « n'ajoute aucun écran, aucune donnée d'exemple ».

## Critères de réussite

- Chaque message produit un diff relisible et une vérification datée.
- Aucune régression découverte plus tard sans savoir quel message l'a causée.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne l'itération un changement par message ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter l'itération un changement par message de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : l'itération un changement par message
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
