# Master Prompt Muse : réécrire un brouillon sans trahir l'intention

## Quand l'utiliser
- L'utilisateur dicte ou colle un brouillon rapide, parfois oral et désordonné.
- La demande mélange plusieurs livrables, contraintes et corrections anciennes.
- Le risque principal est d'exécuter une interprétation au lieu de l'intention réelle.
- L'utilisateur demande explicitement de « reformuler », « structurer » ou
  « transformer en prompt » avant de lancer le travail.
- Ne pas l'utiliser pour un prompt destiné à un outil externe d'image ou de
  vidéo : ces formats ont leurs propres skills spécialisées.

## Principe directeur
Réécrire, c'est clarifier la forme sans déplacer le fond. Chaque fait donné
par l'utilisateur reste un fait ; chaque trou reste un trou signalé. Une
belle structure qui invente un prix, une date, un contact ou une promesse
est un échec, même si elle paraît professionnelle.

## Étape 1 — Extraire avant de rédiger
Lister séparément, dans le brouillon :
1. L'objectif réel : quel résultat visible l'utilisateur veut obtenir.
2. Les faits : noms, prix, dates, numéros, lieux, quantités, liens.
3. Les contraintes : format, durée, résolution, ton, interdits, budget.
4. Les décisions déjà prises qu'il ne faut pas rouvrir.
5. Les inconnues : ce qui manque pour exécuter sans deviner.
Ne commencer la rédaction qu'après cette extraction ; sinon la prose
« lisse » les contradictions au lieu de les montrer.

## Étape 2 — Verrouiller le mot pour mot
- Tout texte dicté comme exact (slogan, script voix, description produit,
  message client) est recopié caractère pour caractère, accents compris.
- Les identifiants (téléphone, adresse, nom propre, référence) sont copiés
  depuis la source, jamais retapés de mémoire.
- Si la transcription vocale semble fautive, montrer la lecture retenue et
  demander confirmation sur ce seul point, sans bloquer le reste.
- Marquer visiblement les passages verrouillés, par exemple entre guillemets,
  pour que l'exécutant sache qu'ils ne se paraphrasent pas.

## Étape 3 — Structurer en quatre blocs
1. **Objectif** : une phrase, résultat observable, destinataire nommé.
2. **Contexte** : faits utiles seulement, sources nommées, état actuel.
3. **Définition de fini** : critères mesurables (durée, taille, nombre de
   pages, résolution, délai, canal de livraison).
4. **Vérification** : comment prouver que c'est fait (mesure, capture,
   relecture, test), et quoi rapporter si un critère échoue.
Ajouter « Hors périmètre » quand le brouillon risque de déborder : ce qui
ne doit pas être fait, publié, payé ou promis sans accord nouveau.

## Étape 4 — Langue et ton
- Conserver la langue du brouillon ; ne traduire que sur demande explicite.
- Garder le niveau de formalité de l'utilisateur envers son destinataire.
- Remplacer le vague par du vérifiable : « rapide » devient un délai,
  « beau » devient des critères visuels nommés, « pas cher » devient un plafond.
- Si un critère ne peut pas être chiffré honnêtement, l'écrire comme
  jugement à valider par l'utilisateur, pas comme fausse précision.

## Étape 5 — Inconnues et questions
- Regrouper les inconnues bloquantes en une seule courte liste numérotée.
- Pour chaque inconnue non bloquante, proposer l'hypothèse par défaut et
  la signaler comme hypothèse, réversible.
- Ne jamais combler un prix, une date limite, un horaire ou un contact par
  une valeur plausible : écrire « à confirmer » à l'endroit exact.
- Une seule question à la fois quand la réponse change toute la structure.

## Sortie attendue
- Le prompt réécrit, prêt à exécuter ou à coller, dans un bloc distinct.
- Avant le bloc : deux ou trois lignes maximum sur ce qui a été clarifié.
- Après le bloc : les inconnues restantes, s'il y en a, sans les noyer.
- Si l'utilisateur voulait seulement la réécriture, ne pas exécuter la
  tâche dans la foulée ; attendre son feu vert.
- Si l'exécution suit immédiatement, appliquer le prompt réécrit tel quel
  et rapporter les écarts éventuels au lieu de les absorber en silence.

## Erreurs à éviter
- Ajouter des étapes « évidentes » que l'utilisateur n'a pas demandées.
- Transformer une préférence ancienne en règle absolue sans la citer.
- Fusionner deux demandes distinctes en un seul livrable flou.
- Promettre un résultat d'outil (qualité, délai, gratuité) non vérifié.
- Réécrire si longuement que le prompt coûte plus cher que la tâche.

## Contrôle final avant envoi
Relire le prompt contre le brouillon ligne par ligne : chaque fait présent,
aucun fait ajouté, chaque contrainte reprise, langue conservée, définition
de fini mesurable, vérification nommée. Tout écart est soit corrigé, soit
signalé explicitement à l'utilisateur.
