# Économie de tokens dans Muse : garder le contexte léger

## Idée centrale
Le contexte est un plan de travail, pas un entrepôt. Tout ce qui est volumineux
et seulement consultable doit vivre dans un fichier ; le contexte ne garde que
ce qui sert à décider maintenant. Économiser ne veut pas dire travailler moins :
cela veut dire payer chaque information une seule fois.

## Ce qui coûte cher sans se voir
- Relire un gros fichier déjà lu dans la même conversation.
- Coller des journaux complets quand trois lignes d'erreur suffisent.
- Lister des milliers de dossiers pour répondre à une question ciblée.
- Refaire une recherche dont le résultat est déjà résumé plus haut.
- Laisser des résultats d'outils bruts s'empiler sans les condenser.
- Reprendre une session froide en rechargeant tout l'historique d'un coup.

## Règle 1 — Les résultats volumineux sortent du contexte
- Écrire les rapports, listes longues et extractions dans `~/workspace/`.
- Ne ramener dans la conversation que le résumé décisionnel et le chemin.
- Nommer les fichiers de façon retrouvable : sujet, date, version.
- Un lien ou un chemin vaut mieux que mille lignes recollées.

## Règle 2 — Lire ciblé, jamais « au cas où »
- Chercher d'abord (grep, recherche mémoire, index), lire ensuite l'extrait.
- Préférer un intervalle de lignes à un fichier entier quand la question
  porte sur un passage précis.
- Vérifier la taille avant d'ouvrir : un fichier énorme se parcourt par
  morceaux choisis, pas d'un bloc.
- Pour les dossiers très peuplés, compter et filtrer avant de lister.

## Règle 3 — Déléguer le borné aux subagents
- Confier à un subagent une recherche ou un lot bien délimité, avec un
  format de rapport court imposé dès le départ.
- Le parent ne reçoit que la conclusion, les preuves et les chemins.
- Ne pas déléguer ce qui tient en un seul appel d'outil direct.
- Plusieurs lots indépendants partent en parallèle plutôt qu'en série.

## Règle 4 — Ne jamais relire ce qui est déjà en contexte
- Avant toute relecture, vérifier si l'information figure déjà dans la
  conversation, la mémoire injectée ou un résumé récent.
- Garde-fou : si relire coûterait de l'ordre de cent mille tokens ou plus
  (gros historique, gros corpus), exiger une raison précise et écrite ;
  sinon travailler depuis le résumé et les fichiers.
- Une relecture ciblée pour vérifier un identifiant exact reste légitime :
  c'est quelques lignes, pas tout le document.

## Règle 5 — Compacter avant l'étouffement
- Vers environ 70 % de contexte utilisé, préparer un résumé structuré
  (voir la skill compaction-contexte-70-pourcent) au lieu d'attendre
  la compaction automatique en pleine tâche délicate.
- Muse compacte nativement et conserve une mémoire durable : s'appuyer
  dessus plutôt que de tout recopier à la main dans chaque message.
- Après compaction, repartir du résumé et des fichiers, sans recharger
  l'ancien historique « pour être sûr ».

## Règle 6 — Travailler chaud, finir propre
- Enchaîner les tâches liées pendant que le contexte est déjà chargé :
  le coût d'entrée est déjà payé.
- Avant une pause, écrire un handoff court (état, décisions, prochaine
  action) pour que la reprise froide coûte quelques lignes, pas un roman.
- Détail et planification : voir la skill cache-chaud-froid-session.

## Honnêteté sur les limites de Muse
- Muse n'affiche pas d'anneaux de consommation temps réel ni de jauges
  5 h / 7 j dans la conversation : ne pas promettre ces indicateurs.
- Les estimations de tokens sont des ordres de grandeur, pas des mesures
  de facturation ; les présenter comme telles.
- Économiser ne justifie jamais de sauter une vérification de sécurité,
  de prix, de date ou d'identifiant : la précision prime sur l'économie.

## Signaux qu'il faut agir
- Les réponses ralentissent ou perdent le fil des décisions anciennes.
- On relit les mêmes fichiers à chaque tour.
- Les résultats d'outils dépassent largement les conclusions qu'on en tire.
- La conversation contient plusieurs sujets sans rapport entremêlés :
  ouvrir un fil séparé ou compacter avant de continuer.

## Contrôle rapide avant un gros appel
Trois questions : ai-je déjà cette information ? Puis-je lire un extrait
au lieu du tout ? Le résultat peut-il aller dans un fichier avec un résumé
court ? Si oui à l'une des trois, appliquer avant d'appeler.
