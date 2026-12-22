---
name: agregateur-cles-gratuites-proxy-llm-prudent
description: "Use when evaluating a free-tier LLM aggregator or local proxy that pools many provider API keys behind one OpenAI-compatible endpoint with automatic failover and key rotation (promised billions of free tokens): where the tokens really come from, horizontal multi-provider use versus same-provider multi-account quota circumvention, provider ToS and data policies, key concentration and secret handling, model-name aliasing, and whether the host agent can even use a custom endpoint. Not for choosing a single free provider (see awesome-free-llm-apis), not for a product fallback chain on the user's own official keys, and never to rotate keys to bypass quotas."
---

# Agrégateur de clés gratuites / proxy LLM : évaluer avant de brancher

## Principe
Un agrégateur de tiers gratuits ne crée aucun token : il additionne les
quotas gratuits de dizaines de fournisseurs derrière un endpoint unique
compatible OpenAI, avec bascule automatique en cas de limite atteinte.
Le chiffre marketing (« milliards de tokens par mois ») est une somme
théorique de catalogues, pas une capacité livrable : chaque fournisseur
garde ses limites par minute et par jour, sa région, sa qualité de modèle
et ses conditions. Le vrai sujet n'est pas le routeur, c'est l'usage
qu'on en fait et les secrets qu'on y concentre.

## La ligne à ne pas franchir
- **Horizontal, en général ordinaire** : un compte propre chez plusieurs
  fournisseurs différents, chacun utilisé dans ses limites, avec un
  fallback documenté quand l'un sature. C'est de l'ingénierie
  multi-fournisseurs.
- **Contournement, interdit ici** : multiplier comptes ou clés chez le
  même fournisseur, ou rotater des clés, pour dépasser un quota gratuit.
  Les conditions des fournisseurs l'interdisent typiquement, et la règle
  de [nom] est explicite : voies officielles gratuites sur ses propres
  comptes seulement, aucun proxy gris ou partagé, aucune rotation pour
  contourner un quota.
- Un outil qui met « key rotation » et l'import de clés en masse au centre
  de sa promesse facilite le second usage sans distinguer les deux. Le
  disclaimer de l'auteur (« expérimentation personnelle, pas de
  production, les conditions de chaque fournisseur s'appliquent ») renvoie
  toute la responsabilité à l'utilisateur : le lire comme un signal, pas
  comme une protection.

## Vérifications avant tout branchement
- **Compatibilité réelle** : l'agent ou l'application cible sait-il
  utiliser un endpoint personnalisé ? Beaucoup d'agents hébergés ne le
  permettent pas ; un proxy parfait mais non branchable vaut zéro. Vérifier
  la liste des clients supportés et la documentation, pas le titre.
- **Données** : les prompts partent vers le fournisseur gratuit choisi par
  le routeur, souvent avec une politique d'amélioration des modèles sur le
  contenu envoyé. Jamais de données client, de secrets ou de code sensible
  dans un tiers gratuit non maîtrisé.
- **Concentration des secrets** : toutes les clés dans un seul processus
  et une seule base, même chiffrée selon l'auteur, forment un coffre
  unique. Les clés se saisissent uniquement dans les formulaires sécurisés
  habituels, jamais en chat ni dans le code ; un installeur en une ligne
  qui télécharge puis exécute, ou un binaire non signé, est refusé.
- **Alias de modèles** : une surface compatible « Anthropic » ou « Gemini »
  ne signifie pas que le vrai modèle répond ; ce sont des alias de
  routage vers des modèles gratuits. Pour du travail client, exiger de
  savoir quel modèle a réellement répondu, et ne jamais présenter un alias
  comme le modèle nommé.
- **Chaîne d'approvisionnement** : catalogue de modèles synchronisé depuis
  un serveur tiers, mises à jour automatiques, exposition réseau local
  possible : chaque flux est une confiance supplémentaire à auditer.
- **Qualité et fiabilité** : pas de modèles frontier, latence variable,
  aucun SLA, qualité qui chute quand les quotas journaliers s'épuisent.
  Incompatible avec une promesse client ou un produit vendu.

## Verdict type
Ne pas installer pour alimenter l'agent principal ni un produit vendu.
La voie propre reste : un ou deux fournisseurs officiels gratuits sur le
compte de l'utilisateur, clé saisie par lui dans un formulaire sécurisé,
fallback explicite et documenté, quotas respectés. Un agrégateur ne se
teste, le cas échéant, qu'en expérimentation personnelle isolée, comptes
propres uniquement, sans données sensibles, après audit du code et accord
explicite.

## Pièges
- Confondre somme de quotas et capacité réelle.
- Croire qu'un endpoint « compatible » donne le modèle du nom affiché.
- Coller des dizaines de clés dans un dashboard tiers sans se demander
  qui peut les lire.
- Laisser la bascule automatique masquer une violation de conditions :
  automatique ne veut pas dire autorisé.
