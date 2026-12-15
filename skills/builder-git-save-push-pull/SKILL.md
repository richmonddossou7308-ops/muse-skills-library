---
name: builder-git-save-push-pull
description: "Use when: saving checkpoints, pushing agent changes to GitHub or pulling human edits back into an AI builder workspace, and keeping the two sides from diverging. Not for: merge/rebase history surgery or resolving already-conflicted files."
---

# Builder IA — save, push, pull depuis l'interface

Dans un builder, deux auteurs écrivent le même code : l'agent IA dans le workspace cloud,
  et l'humain (ou Muse) dans le repo GitHub. Save/push/pull est le protocole de
  synchronisation entre les deux. Biela expose save/push/pull/merge/rebase dans sa page
  GitHub ; Lovable/Bolt ont des équivalents. Sans discipline, on obtient des divergences
  silencieuses et des écrasements.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Le checkpoint avant chaque gros prompt

- Save (commit) avant tout prompt qui touche plus d'un fichier : le checkpoint est le bouton
  annuler.

- Message de commit parlant : « avant refonte panier », pas « update ». L'agent propose
  souvent des messages vides ; les corriger.

- Un checkpoint par intention validée, pas un par micro-ajustement : l'historique doit
  raconter le produit.

## Push : publier l'état du builder

- Relire le diff avant push : fichiers inattendus, secrets, médias lourds, lockfile modifié
  sans raison.

- Push vers la branche du projet builder, jamais directement vers main protégée ; la fusion
  passe par une pull request relue.

- Après push, vérifier sur GitHub que le commit est bien là (l'interface builder peut
  annoncer un succès optimiste).

## Pull : rapatrier le travail humain

- Pull au début de chaque session builder si le repo a bougé (correction Muse, hotfix, autre
  développeur).

- Si le workspace a des modifications non commitées, save d'abord, pull ensuite : jamais de
  pull sur un arbre sale.

- Après pull, redémarrer le dev server et vérifier la preview : un pull peut changer les
  dépendances (lockfile) et exiger une réinstallation.

## Rythme sain

- Session type : pull → checkpoint → prompts → preview QA → save → push → vérification
  GitHub.

- Fin de journée : rien de non poussé dans le workspace. Le workspace est un brouillon,
  GitHub est la vérité.

## Exemple concret

Exemple : le matin, Muse corrige un débordement de texte sur GitHub ; l'après-midi,
  session builder : pull d'abord, sinon l'agent régénère la page et écrase la correction
  au prochain push.

## Pièges à éviter

- Pousser sans relire le diff parce que « l'agent sait ce qu'il fait ».

- Travailler une semaine dans le builder sans push, puis découvrir un workspace
  réinitialisé.

- Puller par-dessus des modifications non sauvegardées et perdre les deux versions.

## Critères d'acceptation

- [ ] Historique lisible, un checkpoint par intention.

- [ ] Aucune session terminée avec du travail non poussé.

- [ ] Diff relu avant chaque push ; commit vérifié sur GitHub.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

