---
name: builder-clarify-before-guessing
description: "Use when: un prompt d'app laisse ambigu un prix, un rôle, un écran, une règle de paiement ou une donnée, et qu'il faut poser les questions qui débloquent avant de générer. Not for: les détails réversibles sans impact (nom d'une variable, ordre d'une liste décorative)."
---

# Builder IA — demander avant de deviner

Un builder qui devine un prix ou un droit d'accès crée un défaut produit, pas un détail. Cette skill trie ce qui doit être demandé de ce qui peut être décidé seul.

## Trier : demander ou décider

| Demander avant de générer | Décider seul et le signaler |
|---|---|
| Prix, frais, devise, moyen de paiement | Nuance exacte d'une couleur dans la palette validée |
| Qui est admin, qui voit les données des autres | Nom interne d'un composant |
| Date limite, lieu, contact affiché | Ordre d'icônes secondaires |
| Ce qui est payant vs gratuit pour l'utilisateur | Micro-animation d'apparition |
| Suppression de données, envoi de messages | Formulation d'un libellé secondaire |

## Formuler les questions

1. Maximum 5 questions par salve, triées par impact ; chaque question propose des options quand c'est possible.
2. Forme : « Pour <point>, je pars sur A ou B ? A implique <conséquence>, B implique <conséquence>. »
3. Regrouper les questions d'une même rubrique (paiement, rôles, écrans) pour éviter les allers-retours.
4. Si l'utilisateur ne répond pas : appliquer l'option la plus réversible, la consigner comme hypothèse visible, et continuer — jamais bloquer sur un détail.
5. Ne jamais reposer une question déjà tranchée dans le brief ou la mémoire du projet.

## Questions qui débloquent presque toujours

- « L'action principale de la V1, c'est bien <X> de bout en bout ? »
- « Les prix affichés sont-ils définitifs en FCFA, taxes et frais de Mobile Money inclus ou en plus ? »
- « Qui peut voir/modifier les données des autres utilisateurs ? »
- « Qu'est-ce qu'on exclut volontairement de la V1 ? »
- « Sur téléphone d'abord, ou ordinateur d'abord ? » (défaut Bénin : téléphone d'abord).

## Consigner les réponses

Chaque réponse devient une décision figée dans le brief du projet (fichier de décisions), datée, pour que les générations suivantes ne la rediscutent pas.

## Critères de réussite

- Aucune génération lancée avec un prix, un rôle ou une règle de paiement deviné.
- Les hypothèses restantes sont listées, réversibles et visibles dans le rapport.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne les questions avant génération ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter les questions avant génération de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : les questions avant génération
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
