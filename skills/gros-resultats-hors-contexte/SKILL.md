---
name: gros-resultats-hors-contexte
description: "Use when: un résultat d'outil risque de noyer la conversation — gros logs, listes récursives, exports, réponses API, lectures de fichiers entiers. Pattern : écrire le brut en fichier, ne remonter que résumé et preuves, paginer, échantillonner, compter avant d'afficher, jamais de dump complet. Not for: le choix d'un plugin d'indexation (context-mode-usage-limites) ni les quotas (suivi-usage-limites-agent)."
---

# Gros résultats hors contexte

## Le pattern en une phrase

Le brut va dans un fichier ; la conversation ne reçoit que le résumé,
les comptages et les extraits qui prouvent la conclusion — avec le
chemin du fichier pour pouvoir y revenir à tout moment.

## Avant de lancer : borner à la source

- Préférer la commande qui compte, filtre ou agrège plutôt que celle
  qui énumère tout : comptage de lignes, regroupement par catégorie,
  motifs d'erreur seulement.
- Limiter dès la commande : nombre de résultats, profondeur de
  récursion, fenêtre de dates, champs affichés.
- Si le volume est imprévisible, rediriger la sortie vers un fichier de
  travail puis l'interroger, au lieu de la recevoir en direct.
- Tester sur un échantillon quand l'opération se répète : un élément
  d'abord, le lot seulement après succès du premier.

## Écrire le brut, remonter le résumé

- Fichier de travail dans l'espace du projet ou en temporaire selon sa
  durée de vie ; nom daté et parlant pour retrouver quelle exécution
  l'a produit.
- Résumé remonté : ce qui a été cherché, combien de résultats, la
  répartition utile, les anomalies, et la conclusion actionnable.
- Preuves : les quelques lignes exactes qui fondent la conclusion,
  copiées du fichier, pas reformulées de mémoire.
- Toujours donner le chemin du brut et, si pertinent, la commande qui
  l'a produit, pour que la vérification soit possible sans tout relire.

## Pagination et échantillonnage

- Lire par tranches avec point de départ et limite explicites ; ne
  jamais relire depuis le début ce qui a déjà été résumé.
- Échantillonner intelligemment : début, fin, et zones d'erreur ;
  un échantillon homogène vaut mieux qu'un début interminable.
- Pour les listes longues : trier, dédupliquer et compter avant
  d'afficher ; montrer les extrêmes et les exceptions plutôt que le
  milieu prévisible.
- Pour les journaux : extraire les lignes d'erreur et leur contexte
  immédiat, compter les répétitions au lieu de les répéter.

## Ce qui ne doit jamais arriver

- Dump complet d'un gros fichier ou d'une longue sortie dans la
  conversation « au cas où » : il consomme le contexte, survit à la
  compaction sous forme de résumé flou, et n'aide personne.
- Recopier le même gros résultat dans plusieurs messages ou rapports.
- Résumer sans garder le brut quand la conclusion pourrait être
  contestée : sans source relisible, le résumé devient une affirmation.
- Laisser traîner des bruts contenant des données sensibles : les
  fichiers de travail suivent les mêmes règles de discrétion que la
  conversation, et les secrets n'y entrent pas.

## Cas fréquents dans ce workspace

- Inventaire de milliers de skills : compter, filtrer par motif de nom,
  ne lire que les voisines pertinentes.
- Logs de build ou de déploiement : erreurs et dernières lignes,
  pas le déroulement complet.
- Résultats de recherche web ou d'API : retenir les entrées utilisées,
  avec leurs liens exacts, pas la page entière.
- Rapports de subagents : le rapport final porte les faits et les
  chemins ; les explorations intermédiaires restent dans leurs fichiers.

## Vérification avant de conclure

- Le résumé correspond-il aux comptages du fichier brut ?
- Les extraits cités existent-ils tels quels dans le brut ?
- Reste-t-il une zone non échantillonnée qui pourrait contenir le
  contre-exemple ? Si oui, la sonder avant d'affirmer.
- Le chemin du brut est-il indiqué là où la conclusion est présentée ?
