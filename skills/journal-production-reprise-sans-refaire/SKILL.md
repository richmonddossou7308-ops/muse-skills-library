---
name: journal-production-reprise-sans-refaire
description: "Activer pour journaliser une production longue afin de reprendre après interruption sans régénérer ce qui existe déjà : décisions, fichiers, empreintes, bloqueurs. Ne pas activer pour un journal personnel ni pour la comptabilité. Voisines : regie-pipeline-episodes-fichiers-etats, tableau-bord-production-2-posts-jour, pipeline-review."
---

# Journal de production et reprise sans refaire

## Problème résolu
Les productions longues s'interrompent : quota épuisé, session
coupée, validation en attente. Sans journal, la reprise régénère
des clips déjà bons, redemande des décisions déjà prises et perd
les motifs de rejet.

## Entrée de journal, format court
Date et heure, épisode, geste accompli, fichiers produits avec
chemins, décision prise et sa raison, bloqueur restant, prochain
geste précis. Une entrée par session de travail, écrite avant de
fermer, pas de mémoire le lendemain.

## Empreintes et versions
Pour chaque fichier coûteux à produire, clip, voix, montage,
noter taille et empreinte courte. À la reprise, vérifier que le
fichier présent est bien celui du journal avant de le réutiliser ;
un fichier tronqué se régénère, un fichier intact ne se touche pas.

## Décisions à ne pas redemander
Le journal distingue trois catégories : décidé par l'utilisateur,
décidé par l'agent dans son mandat, en attente de réponse. Une
question déjà tranchée ne se repose pas ; une question en attente
se repose une fois, avec le contexte, pas en boucle.

## Reprise en cinq minutes
1. Lire la dernière entrée et l'état de régie de chaque épisode.
2. Vérifier l'existence des fichiers cités comme produits.
3. Relever les bloqueurs : quota, crédits, feu vert, photo.
4. Reprendre au prochain geste écrit, pas au début du pipeline.
5. Écrire l'entrée du jour dès le premier geste accompli.

## Limites
Le journal ne contient ni mot de passe, ni clé, ni coordonnées
privées de tiers. Il cite les consentements par leur identifiant
de registre, sans recopier leur contenu.

## Exemple d'entrée
13 déc. 21 h, P03, clips P03-01 à P03-08 générés et acceptés,
P03-09 rejeté barbe apparue, repli plan d'écoute décidé,
bloqueur quota du jour épuisé, prochain geste régénérer
P03-10 demain matin avec l'image de base v2.
## Ce qu'on ne journalise pas
Impressions sans décision, chiffres d'audience détaillés qui
ont leur propre suivi, et tout secret d'accès. Le journal reste
un outil de production relisible en deux minutes.

## Archivage du journal
À la fin d'une histoire en plusieurs parties, le journal se
range avec les scripts et les voix de la série. Il sert de
mémoire pour la partie suivante : ce qui avait échoué, ce qui
avait été décidé, et pourquoi, sans rouvrir les discussions.

## Fréquence d'écriture
Une entrée par session, même courte, vaut mieux qu'un long
récapitulatif hebdomadaire reconstruit de mémoire. Les motifs
de rejet et les quotas consommés s'oublient en une journée ;
écrits le soir même, ils guident la session du lendemain.
## Partage avec un autre agent
Un autre agent qui reprend la production lit le journal et
l'index de régie avant tout geste, puis écrit sa première
entrée en reprenant exactement le prochain geste indiqué.
