# Skill Distill — Claude apprend ton travail à un modèle gratuit

Source : guide Loucash « Skill Distill : Claude apprend ton travail à un modèle gratuit » + dépôt GitHub sybil-solutions/skill-distill (MIT, créé le 21 nov. 2026, 1 414 étoiles au 10 déc. 2026), lus déc. 2026. Les prompts d'installation du guide ne sont **pas reproduits** ici — la méthode est résumée seulement.

Utilise cette skill pour transformer une tâche réussie avec Claude en fiche d'instructions qu'un modèle open source gratuit sait refaire, en corrigeant la fiche jusqu'à ce que l'élève égale le prof.

## Le principe prof / élève

À la fin d'une session réussie avec Claude Code, Claude écrit une fiche d'instructions (un skill) et la donne à un **élève** : un modèle open source, en local avec Ollama (gratuit) ou DeepSeek par API (payant à l'usage). Il regarde l'élève travailler, compare son résultat au sien, corrige la fiche au premier endroit où l'élève s'est trompé, et recommence. Trois essais par version de fiche, sur trois copies propres du projet, jusqu'à ce que l'élève égale la référence. C'est toi qui tranches, résultats côte à côte. Tâche par tâche, jamais tout Claude d'un coup — un petit modèle n'arrivera pas à tout refaire.

## La boucle

1. Claude lit la session et écrit un skill pour l'élève.
2. Il lance l'élève dans tmux, sur une copie propre de l'état de départ, avec la demande d'origine et le skill.
3. Il compare ce que l'élève a produit avec ce que la référence a produit.
4. Il trouve le premier endroit où l'élève s'est trompé et corrige le skill à cet endroit.
5. Il recommence, trois essais par version, jusqu'à ce que l'élève égale la référence. Un essai réussi par chance ne prouve rien.
6. Le prof montre la référence et les meilleurs résultats de l'élève côte à côte ; le skill ne compte comme terminé que si tu l'acceptes.

Le résultat, c'est deux choses : le skill « opérateur » réutilisable et un skill « produit » pour une tâche, un modèle et un outil donnés.

## Les règles de la fiche

- Elle enseigne les étapes, les décisions, les pièges et les vérifications — **jamais le résultat final de la référence**, jamais un script qui l'écrit. L'élève doit savoir refaire, pas recopier. Courts extraits seulement là où l'élève n'arrive pas à bien faire une partie autrement.
- Les vérifications sont testées d'abord sur la référence : une vérification qui échoue sur la référence est une vérification cassée.
- L'élève reçoit la demande mot pour mot, un état de départ propre, et le skill. Rien d'autre.

## La sécurité

- L'élève travaille sur des copies, jamais sur le projet original, jamais avec les mots de passe ou les clés de production. Ne jamais lancer la distillation sur un projet qui contient des accès à ta production.
- Les journaux restent dans `runs/`, ignoré par git : ils contiennent les chemins de ta machine et ton contexte. Ne jamais les envoyer sur GitHub.

## Prérequis et coûts

- Claude Code (payant, abonnement ou API), Mac ou PC Linux, de préférence un projet suivi par git, tmux, Python 3.10+.
- Ollama et les modèles locaux gratuits (16 Go de mémoire vive au minimum pour un élève local) ; DeepSeek payant à l'usage (aucun tarif donné dans les pages lues).
- Installation ~15 min + téléchargement du modèle ; une distillation de quelques minutes à plus d'une heure.
- Outils élèves : omp (oh-my-pi) est le seul testé par l'auteur ; Codex testé comme prof ; pi et opencode écrits, non testés — ne pas les présenter comme fonctionnels.

## Ce qui se transpose chez toi

Tes tâches répétées (montage d'une pub selon un gabarit, vérification d'un rendu, préparation d'un post) sont le cas d'usage exact — chaque fiche fait gagner du quota Claude la fois suivante. La boucle en trois essais est la même exigence que ta règle « vérifier avant de livrer ».

## Limites

- Fait pour Claude Code et Codex, **pas pour Muse** — compatibilité avec Muse non établie.
- Si après plusieurs versions l'élève n'y arrive pas, Claude s'arrête et dit franchement ce qu'il ne sait pas faire.
- Aucun résultat chiffré ni gain promis dans le guide ni dans le dépôt.
- Tes capacités machine (16 Go minimum pour un élève local) n'ont pas été vérifiées ici — ne pas affirmer que tu peux faire tourner un modèle en local.
