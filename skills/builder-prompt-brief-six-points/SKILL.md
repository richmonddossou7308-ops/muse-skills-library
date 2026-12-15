---
name: builder-prompt-brief-six-points
description: "Use when: rédiger le premier prompt d'un builder d'app IA (Lovable, Bolt, Biela, Muse) pour un site, une boutique, un CRM ou un jeu, en couvrant type, objectif, utilisateurs, écrans, données, règles, style et exclusions. Not for: un petit correctif sur une app existante (voir builder-one-change-per-message)."
---

# Builder IA — prompt en 6 points (brief complet)

Les builders devinent ce qu'on ne dit pas — et devinent mal sur les prix, les rôles et les pays. Ce brief en 6 points (décliné en 9 rubriques) force l'essentiel avant la première génération. Aucun compte requis pour préparer le brief ; le builder hébergé choisi peut exiger compte et crédits.

## Les 6 points

1. **Type et qui** : nature de l'app (boutique, réservation, concours, jeu) et pour qui, en une phrase. « Boutique mobile pour une boulangerie à Calavi, clients qui commandent par WhatsApp. »
2. **Objectif unique de la V1** : l'action qui doit réussir de bout en bout. Tout le reste est secondaire ou exclu.
3. **Utilisateurs et rôles** : qui voit quoi, qui peut créer/modifier/supprimer, qui est admin. Voir builder-roles-permissions-matrix.
4. **Écrans** : liste ordonnée dans l'ordre de découverte, avec pour chacun le contenu réel et les états vide/chargement/erreur.
5. **Données** : entités, champs, exemples réels, source de vérité, ce qui est public ou privé.
6. **Règles, style, exclusions** : règles métier (prix FCFA, paiement Mobile Money SASPay/Flutterwave — Stripe n'accepte pas le Bénin en direct), style visuel, et ce qu'il ne faut surtout pas construire.

## Gabarit copiable

```text
Crée <type d'app> pour <utilisateurs> à <lieu/contexte>.
Objectif V1 : <action complète de bout en bout>.
Rôles : <rôle = droits>. Écrans : <1... 2... 3...>.
Données réelles : <exemples exacts, prix en FCFA>.
Règles : <paiement, délais, validations, interdits>.
Style : <fluide premium, zéro débordement de texte, bouton retour partout, mobile d'abord>.
Exclusions : ne construis pas <...>. N'invente ni prix, ni contact, ni date.
Avant de coder, pose-moi tes questions sur tout point ambigu.
```

## Règles d'or

- Contenu réel dès le premier prompt : les vrais noms et prix révèlent les débordements que le faux texte cache.
- Une phrase par rubrique vaut mieux qu'un paragraphe flou ; les listes ordonnées guident la génération.
- Terminer par la demande de questions (voir builder-clarify-before-guessing) : corriger un malentendu avant le code coûte un message, après il coûte une régénération.
- Vidéo éventuelle : 720p, aucun filigrane ; le préciser dans le style si l'app embarque de la vidéo.

## Exemple rempli (concours)

« Site d'inscription à un concours d'éloquence à Lokossa. Objectif V1 : un candidat s'inscrit, paie 1 100 FCFA par Mobile Money (SASPay) et reçoit un reçu. Rôles : candidat, coordinateur admin. Écrans : accueil, règlement, inscription, paiement, reçu, admin. Exclusions : pas de vote public en V1, aucun faux candidat. »

## Critères de réussite

- Un lecteur peut dire sans hésiter : pour qui, quelle action, quels écrans, quelles données, quelles règles, quoi d'exclu.
- Aucun prix, contact ou date inventé dans le brief ; les inconnues sont marquées « à confirmer ».

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne le brief initial en 6 points ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter le brief initial en 6 points de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : le brief initial en 6 points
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
