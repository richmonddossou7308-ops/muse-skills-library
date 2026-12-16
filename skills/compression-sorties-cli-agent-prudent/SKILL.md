---
name: compression-sorties-cli-agent-prudent
description: "Use when: évaluer ou brancher un compresseur de sorties CLI pour agent de code type RTK (Rust Token Killer) qui réécrit les commandes shell via hook et filtre logs, tests et diffs avant le contexte. Couvre licence mixte Apache/BUSL, télémétrie opt-in, pipelines communautaires non vérifiés, routage vers un modèle moins cher avec clé fournie, et mesure honnête des gains. Not for: l'économie de contexte générale (economie-tokens-contexte-muse), l'indexation hors conversation (context-mode-usage-limites), ni l'installation sans accord explicite."
---

# Compression des sorties CLI pour agent : évaluation prudente (cas RTK)

## Ce que fait ce type d'outil

Un binaire local se place entre l'agent de code et le shell : un hook
(PreToolUse chez Claude Code) réécrit chaque commande en équivalent filtré,
et la sortie — logs de test, diffs, listes, erreurs répétitives — est
groupée, tronquée et dédupliquée avant d'entrer dans la fenêtre de
contexte. Les échecs, messages d'erreur et traces doivent rester entiers.
Variantes récentes : proxy sur le trafic API, pipelines de règles
partageables, routage des grosses lectures vers un modèle moins cher.

## Lire les chiffres honnêtement

- « Jusqu'à 90 % » porte sur la **sortie de commande**, pas sur la facture :
  la sortie shell n'est qu'une part des tokens d'entrée, eux-mêmes une part
  du coût total. Une moyenne annoncée autour de 56 % sur les commandes
  réécrites est le chiffre à retenir, pas le maximum.
- Les compteurs internes estiment souvent les tokens (octets/4) sans vrai
  tokenizer : pourcentages utilisables, valeurs absolues approximatives.
- Exiger la méthodologie par commande et les cas où l'outil perd ; mesurer
  chez soi sur quelques jours avant de conclure.

## Licence : vérifier l'édition exacte

- Cas RTK (vérifié déc. 2026) : CLI Apache-2.0, mais moteur de pipelines
  et démon proxy sous BUSL-1.1 (source-available). Usage en production
  gratuit ; offrir l'outil ou un dérivé à des tiers comme produit ou
  service commercial exige une licence séparée.
- Une édition 100 % Apache existe (`rtk-oss`, sans moteur) pour les
  contextes sensibles à la licence. Ne pas intégrer le moteur BUSL dans un
  produit vendu (ex. Richo, ClientPlus) sans décision explicite.
- L'offre équipe payante (observabilité, garde-fous, gouvernance) est un
  produit séparé : prix par siège, essai, jamais nécessaire en solo.

## Risques à cadrer avant tout branchement

1. **Installation** : refuser le script d'installation en une ligne aveugle ; préférer le
   gestionnaire de paquets officiel ou le binaire de release avec empreinte
   vérifiée, script relu ligne par ligne.
2. **Hook qui réécrit les commandes** : il voit et modifie chaque appel
   shell de l'agent. Tester sur un projet copie, vérifier que les commandes
   destructrices, les secrets affichés et les codes de sortie restent
   fidèles, et savoir désactiver le hook en une commande.
3. **Compression qui cache** : un détail tronqué peut masquer la vraie
   cause d'un échec. Garder un moyen de relire la sortie complète
   (bypass/recall) et désactiver le filtre pour le débogage délicat.
4. **Pipelines communautaires** : non vérifiés par l'éditeur, économies
   auto-déclarées ; une règle peut réécrire des commandes et envoyer du
   contenu aux modèles qu'elle déclare. Relire chaque règle avant
   installation, comme un script tiers.
5. **Routage vers un modèle moins cher** : optionnel, clé fournie par
   l'utilisateur, contenu des fichiers envoyé à ce fournisseur. Jamais de
   clé grise ou partagée ; jamais de données clients sans décision.
6. **Télémétrie** : vérifier qu'elle est opt-in et coupée par défaut, sans
   contenu de commande ni de fichier ; la laisser coupée sauf choix contraire.

## Application au contexte [nom]

- Muse n'est pas Claude Code : le hook ne se branche pas tel quel ici.
  L'équivalent déjà en place — résultats volumineux en fichiers, lectures
  ciblées, résumés décisionnels, subagents bornés — couvre l'essentiel du
  gain sans binaire tiers.
- Pertinent seulement le jour où [nom] utilise Claude Code, Cursor ou
  Codex sur sa propre machine, ou pour Richo comme idée de conception
  (filtrer les sorties d'outils avant le contexte), en réimplémentant le
  principe, pas en embarquant le moteur BUSL.
- Aucun compte, aucune clé, aucun paiement pour la CLI gratuite ; tout
  palier équipe repasse par une évaluation prix/preuves séparée.
