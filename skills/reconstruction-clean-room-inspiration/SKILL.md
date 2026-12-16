---
name: reconstruction-clean-room-inspiration
description: "Reconstruire proprement un site, une app ou un jeu inspiré d'un produit existant, à partir du comportement observable et d'une spécification fonctionnelle originale, sans copier code, textes, logos, images, sons, polices propriétaires ni assets protégés. Use when: refaire un outil type Adobe, alternative open source à un service, s'inspirer d'une interface, reconstruire un gameplay ou un workflow, Craft Anything. Not for: clone pixel-perfect d'un tiers, extraction d'assets, contournement DRM/login/anti-triche/paiement, ni reproduction d'une marque."
---

# Reconstruction clean-room par inspiration

Objectif : obtenir un produit utile et original qui répond au même besoin,
pas une copie déguisée. La ressemblance fonctionnelle générale est le point
de départ ; l'expression concrète (code, texte, visuel, son, marque) doit
être refaite ou remplacée par des éléments libres et documentés.

## Porte droits, avant tout travail

1. Identifier le produit de référence, son éditeur et ce que l'utilisateur
   possède ou a le droit d'examiner : son propre logiciel, une licence, une
   autorisation écrite, ou seulement l'usage public normal.
2. Lire les conditions d'utilisation pertinentes quand elles existent :
   rétro-ingénierie, extraction automatisée, usage commercial, marques.
3. Classer chaque élément visé : idée/fonction générale, fait observable,
   expression protégée probable, marque, donnée personnelle, secret.
4. Refuser les demandes de contournement : DRM, connexion, anti-triche,
   paywall, limites d'un fournisseur d'IA, clés ou comptes partagés.
5. Si le droit d'examiner n'est pas établi, rester sur l'observable public
   normal et sur une conception indépendante ; ne pas ouvrir le code interne,
   les fichiers d'installation ou les ressources embarquées du tiers.

## Spécification depuis l'observable

- Décrire le besoin utilisateur en une phrase, sans nom de marque dans le
  produit final.
- Cartographier les parcours : entrée, actions principales, états vides,
  erreurs, sortie, raccourcis, accessibilité.
- Noter les comportements mesurables : formats lus/écrits, limites, temps,
  règles de calcul, cas limites, messages d'erreur génériques.
- Séparer observation et interprétation : « le bouton confirme » est un fait,
  « leur algorithme fait X » est une hypothèse à tester ou à abandonner.
- Écrire la spécification avec ses propres mots, ses propres exemples et ses
  propres données de test ; ne pas recopier aide, tutoriels ou microcopy.
- Définir ce qui sera volontairement différent : nom, identité visuelle,
  organisation, textes, illustrations, sons, valeurs par défaut.

## Conception originale

1. Choisir une architecture adaptée au besoin réel, pas forcément la pile
   supposée de l'original.
2. Dessiner les écrans depuis la spécification, avec une grille, une palette
   et une typographie propres ou sous licence libre vérifiée.
3. Utiliser uniquement des assets créés, libres de droits documentés, ou
   fournis par l'utilisateur avec droits confirmés ; tenir un registre
   d'origine pour chaque asset.
4. Écrire le code de zéro ; les bibliothèques open source sont admises avec
   leur licence respectée et leurs notices conservées.
5. Ne jamais reprendre logo, nom, slogan, icônes distinctives, captures,
   photos, musiques, voix, niveaux de jeu, personnages ou textes du tiers.
6. Pour un jeu : mécanique générale et sensation peuvent inspirer, mais
   niveaux, art, musique, noms et équilibrage chiffré copié sont à refaire.
7. Pour un outil type Adobe : viser le workflow et les formats ouverts,
   tester l'interopérabilité sur des fichiers créés par l'utilisateur,
   sans promettre une compatibilité totale non mesurée.

## Comparaison sans copie

- Comparer des résultats fonctionnels : tâche accomplie, temps, erreurs,
  formats, accessibilité, performance, pas une superposition pixel à pixel
  destinée à effacer toute différence.
- Les captures de référence restent des documents de travail internes quand
  leur usage est permis ; elles ne partent pas dans le produit livré.
- Chaque écart trouvé se corrige dans la spécification ou le code original,
  jamais en important un élément protégé.
- Tester sur mobile et desktop, clavier, lecteur d'écran quand pertinent,
  états vides et erreurs, fichiers réels de l'utilisateur.

## Sécurité d'exécution

- Tout outil tiers d'analyse ou de génération s'évalue avant usage : source
  officielle, licence, signatures ou sommes de contrôle quand publiées,
  permissions demandées, accès réseau, scripts d'installation.
- Un agent de code agit avec les droits de l'utilisateur : dossier de travail
  isolé, approbation des commandes sensibles, aucune clé dans le chat,
  dépendances épinglées et relues.
- Les restrictions d'un fournisseur d'IA se respectent : changer d'outil ne
  donne pas le droit de reproduire un contenu protégé ni de contourner ses
  limites ; en cas de refus fondé, reformuler vers une création originale.

## Livrable et critères de réussite

- Produit fonctionnel sous un nom propre, sans marque ni asset du tiers.
- Registre des licences et origines d'assets joint au projet.
- Note de différenciation : ce qui est inspiré fonctionnellement, ce qui a
  été créé, ce qui reste incertain juridiquement.
- Tests mesurés : parcours principaux, formats, performance, accessibilité.
- Aucune promesse de légalité absolue : en cas de commercialisation d'un
  produit très proche d'un tiers, recommander un avis juridique local.

## Voisines

- `securite-logiciels-clones-alternatives-legales` : choisir une alternative
  existante plutôt que reconstruire.
- `audit-differenciation-propriete-reconstruction` : audit final avant
  publication ou vente.
- `clone-site` et `web-clone` existent dans la bibliothèque : ne les suivre
  que pour un site appartenant à l'utilisateur ou avec autorisation claire.
