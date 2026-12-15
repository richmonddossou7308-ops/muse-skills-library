---
name: builder-acceptance-criteria-screens
description: "Use when: écrire, pour chaque écran d'une app générée, les critères observables qui prouvent qu'il est fini (contenu, états, retour, mobile, performance). Not for: les tests unitaires du code interne."
---

# Builder IA — critères d'acceptation par écran

« C'est fini » sans critères est une opinion. Un critère d'acceptation se coche en regardant l'app sur un téléphone, pas en lisant le résumé du builder.

## Gabarit par écran

```text
Écran : <nom> (<route>) — rôle : <qui>
Contenu réel affiché : <libellés, prix FCFA, dates exacts>
Action principale réussie : <résultat observable + confirmation>
États : vide / chargement / erreur / accès refusé — chacun montré ou testé
Retour : bouton présent, mène à <écran>
Mobile : aucun débordement de texte, zones tactiles suffisantes, texte de formulaire lisible
Vitesse : premier affichage fluide, médias paresseux, pas de blocage
```

## Critères transverses de l'utilisateur

- Fluidité premium : défilement sans saccades, animations sobres, aucun média qui démarre tout seul en masse.
- Zéro texte qui déborde de son panneau, sur téléphone, tablette et ordinateur, avec les libellés réels les plus longs.
- Bouton retour ou annulation sur chaque panneau et formulaire ; jamais d'impasse.
- Descriptions complètes, jamais tronquées en silence ; prix et frais affichés avant tout paiement.
- Vidéo éventuelle en 720p sans filigrane ; aucun faux contenu présenté comme réel.

## Procédure de recette

1. Parcourir les écrans dans l'ordre du parcours V1, téléphone d'abord, critères sous les yeux.
2. Cocher seulement ce qui est vu ; tout écart devient une entrée de file de suivis priorisée.
3. Refaire le parcours principal après chaque correction (non-régression).
4. La recette est terminée quand tous les critères du MVP sont cochés, pas quand le temps est écoulé.

## Exemple — écran paiement concours

Montant total exact affiché avant paiement, moyens Mobile Money proposés, échec de paiement expliqué sans perdre l'inscription, reçu avec numéro après succès, retour vers l'accueil présent.

## Critères de réussite

- Chaque écran du MVP a ses critères cochés avec preuve (capture ou test daté).
- Aucun critère « à peu près » : observable ou pas fini.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne les critères d'acceptation par écran ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter les critères d'acceptation par écran de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : les critères d'acceptation par écran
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
