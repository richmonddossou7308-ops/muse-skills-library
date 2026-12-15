# Cache chaud / froid : planifier les sessions Muse sans reprise coûteuse

## Le modèle mental
Une session « chaude » est une conversation où le contexte utile est déjà
chargé : fichiers lus, décisions présentes, specs en tête. Continuer y coûte
peu par tâche. Une reprise « froide » repart de zéro : il faut recharger,
relire et re-décider, ce qui coûte des tokens et introduit des erreurs.
Le but n'est pas de ne jamais s'arrêter, mais de choisir où l'on s'arrête.

## Adaptation honnête à Muse
- Muse conserve une mémoire durable et compacte nativement les longues
  conversations : une reprise n'est jamais un vrai zéro.
- En revanche, Muse n'expose pas dans la conversation d'anneaux de
  consommation en temps réel ni de jauges par fenêtre de quelques heures
  ou de quelques jours : ne jamais promettre ces indicateurs.
- « Chaud » et « froid » sont donc des repères de planification, pas des
  mesures d'interface ; les durées de refroidissement exactes ne sont pas
  connues et ne doivent pas être inventées.

## Planifier le travail lourd en session chaude
- Regrouper les tâches qui partagent les mêmes fichiers, specs et décisions
  dans une même session, tant que tout est chargé.
- Faire les vérifications coûteuses (relectures, comparaisons, audits)
  pendant que les sources sont déjà en contexte.
- Reporter à une session neuve ce qui n'a aucun rapport : un sujet étranger
  dans une session chaude pollue le contexte sans profiter de sa chaleur.
- Annoncer le regroupement à l'utilisateur quand il change l'ordre promis
  des livrables ; l'économie ne prime pas sur un délai convenu.

## Éviter les reprises froides coûteuses
- Ne pas rouvrir un gros historique entier pour retrouver une seule valeur :
  chercher dans la mémoire, le résumé ou le fichier, puis lire l'extrait.
- Garde-fou : toute relecture massive, de l'ordre de cent mille tokens ou
  plus, exige une justification précise ; sinon repartir des résumés.
- Si la reprise froide est inévitable, la traiter comme un démarrage
  propre : résumé d'état d'abord, lectures ciblées ensuite, jamais
  l'inverse.

## Handoff écrit avant chaque pause significative
Écrire, dans un fichier du workspace ou en mémoire selon la durée visée :
1. L'objectif et le destinataire, en une phrase.
2. Les décisions prises et les options écartées, datées.
3. Les specs exactes verrouillées, copiées sans paraphrase.
4. L'état de chaque livrable : fait, en cours, validation en attente,
   avec chemins et liens.
5. Les blocages et la personne qui doit décider.
6. La prochaine action unique, concrète, avec son critère de réussite.
Un handoff de quinze lignes bien faites remplace une relecture de
plusieurs dizaines de milliers de tokens.

## Reprise : le protocole froid
1. Lire le handoff ou le résumé de compaction en premier.
2. Vérifier l'état réel des fichiers cités avant de croire le résumé :
   un livrable a pu changer entre-temps.
3. Ne rouvrir que les sources nécessaires à la prochaine action.
4. Signaler à l'utilisateur ce qui a été repris et ce qui reste incertain,
   plutôt que de simuler une continuité parfaite.

## Rythme de travail conseillé
- Sessions chaudes pour produire et vérifier enchaîné.
- Pauses placées aux frontières naturelles : livrable terminé, décision
  en attente, phase suivante clairement nommée.
- Jamais de pause au milieu d'une vérification sans écrire son état partiel.
- Travail récurrent ou planifié : laisser la tâche programmée porter ses
  propres instructions complètes, car elle démarrera froide par nature.

## Signaux d'alerte
- On relit les mêmes gros fichiers à chaque reprise.
- Les mêmes questions reviennent parce que les réponses n'ont pas été écrites.
- Une session mélange trois projets et chaque tour recharge les trois.
- Le handoff existe mais personne ne le lit avant de repartir.

## Contrôle avant de fermer une session
Trois questions : la prochaine action est-elle écrite ? Les specs exactes
sont-elles copiées quelque part de durable ? Un repreneur froid peut-il
continuer sans me reposer une question déjà tranchée ? Si non, écrire le
handoff maintenant, pendant que c'est encore chaud et gratuit.
