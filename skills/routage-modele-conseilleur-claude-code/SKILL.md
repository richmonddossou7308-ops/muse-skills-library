---
name: routage-modele-conseilleur-claude-code
description: "Use when: configurer ou évaluer le routage de modèles Claude Code pour dépenser moins de tokens — modèle principal milieu de gamme, modèle fort en conseilleur (advisor) consulté aux décisions, modèle léger pour les subagents de recherche ; réglages /model, /advisor, advisorModel, CLAUDE_CODE_SUBAGENT_MODEL, mesure /usage avant/après. Not for: économie de contexte générale dans Muse, profils multi-fournisseurs, ni promesse d'économie sans mesure."
---

# Routage de modèles Claude Code : exécutant, conseilleur, subagents

## Idée centrale
Ne pas payer le modèle le plus fort pour chaque geste. Un modèle milieu de
gamme exécute le quotidien, un modèle fort ne sert que de conseilleur aux
moments de décision, et un modèle léger absorbe les recherches et lectures
simples en subagents. Le gain vient de la répartition, pas d'un réglage
magique, et il se mesure, il ne se promet pas.

## La répartition en trois rôles
- **Exécutant (modèle principal)** : écrit le code, lance les tests, fait le
  travail du jour. C'est lui qui consomme l'essentiel des tokens, donc un
  modèle milieu de gamme suffit pour la plupart des tâches.
- **Conseilleur (advisor)** : modèle égal ou plus fort que l'exécutant,
  consulté avant de choisir un chemin, quand une erreur se répète, et avant
  de déclarer la tâche terminée. Il conseille, il ne touche pas au code.
  Chaque consultation coûte des tokens : sur tâche courte, elle peut coûter
  plus qu'elle ne rapporte ; sur tâche longue, elle évite les impasses.
- **Subagents légers** : recherche de fichiers, lecture de documentation,
  résumés. Travail simple et volumineux, modèle le moins cher, rapport court
  ramené à la conversation principale.

## Réglages Claude Code (à vérifier dans la doc du jour)
La fonction conseilleur est expérimentale/bêta : noms, prix et
disponibilité peuvent changer. Toujours relire la documentation officielle
avant de conseiller un réglage, et ne jamais présenter un chiffre de
benchmark du fournisseur comme une garantie pour la tâche de l'utilisateur.

- Modèle principal : `/model` puis choisir, ou `/model <nom>` ; le choix se
  sauvegarde dans le champ `model` des settings utilisateur.
- Conseilleur : `/advisor <modèle fort>`, ou le champ `advisorModel` dans
  les settings, ou un flag de session. `/advisor off` pour couper.
  Contraintes connues : compte Anthropic (abonnement ou API), pas tous les
  hébergeurs tiers ; le conseilleur doit être au moins aussi capable que
  l'exécutant ; les subagents héritent du conseilleur configuré ; les tokens
  du conseilleur comptent dans le quota d'abonnement.
- Subagents : variable d'environnement du modèle de subagent dans le bloc
  `env` des settings. Attention, un subagent qui déclare son propre modèle
  ignore cette variable ; forcer tous les subagents sur le modèle léger peut
  dégrader les subagents qui font du vrai raisonnement. Ne forcer que si
  tous les subagents sont de la recherche/lecture simple.
- Alternative plus simple : mode plan sur modèle fort, exécution sur modèle
  milieu de gamme. Moins flexible que le conseilleur, mais prévisible.

## Quand ça vaut le coup, quand non
- **Oui** : tâche longue, plusieurs chemins possibles, erreurs qui se
  répètent, revue finale avant production, beaucoup de lecture/recherche
  déléguable.
- **Non** : tâche courte ou mécanique (renommer, formater, chercher un
  texte) ; là, modèle léger ou milieu de gamme seul, sans conseilleur.
- **Tout en modèle fort** : si chaque étape exige le meilleur raisonnement,
  changer le modèle principal plutôt qu'empiler les consultations.

## Prompts de pilotage (originaux, à adapter)
- Plan d'abord : « Avant d'écrire du code, consulte le conseilleur et
  propose un plan en étapes courtes pour [tâche]. Exécute ensuite sans
  reconsulter, sauf si une erreur se répète. »
- Erreur persistante : « Cette erreur est revenue : [erreur]. Consulte le
  conseilleur, explique la cause probable, corrige avec le plus petit
  changement possible. »
- Revue finale : « Tâche terminée : [tâche]. Fais relire par le
  conseilleur : tests, cas limites, risques en production. Liste ce qu'il
  faut corriger avant de dire que c'est prêt. »
- Délégation simple : « Utilise des subagents pour chercher les fichiers et
  lire la documentation utile ; ramène un résumé court par sujet. »
Il n'y a pas de réglage du nombre de consultations : c'est l'instruction de
la tâche qui borne, donc l'écrire explicitement.

## Mesurer avant de conclure
- Lancer une tâche longue représentative, suivre la consommation avec la
  commande d'usage de l'outil, conseilleur inclus.
- Comparer à tâche comparable sans conseilleur, même périmètre, avant de
  parler d'économie. Un pourcentage de benchmark fournisseur n'est pas la
  facture de l'utilisateur.
- Sur abonnement, le coût réel est le quota consommé, pas un prix par token :
  dire lequel des deux on mesure.

## Garde-fous [nom]
- Aucun abonnement ni clé API sans son accord explicite ; Muse fait déjà
  ce travail sans nouveau compte, cette skill sert si Claude Code est utilisé
  sur sa machine ou pour concevoir le routage de Richo.
- Pour Richo : réimplémenter le principe (exécutant gratuit, escalade rare
  vers plus fort, subagents légers bornés) avec les routes gratuites
  officielles, quotas affichés, jamais de clé grise ni de rotation de clés.
- Ne jamais recopier un guide tiers : méthode réécrite, chiffres cités comme
  mesures du fournisseur avec leurs conditions, pas comme promesses.
