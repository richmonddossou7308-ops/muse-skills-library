---
name: revue-diff-invariants-regressions
description: "Use when: relire un diff/commit/branche pour bugs, régressions et invariants cassés avant fusion ou déploiement, avec verdict et findings prouvés. Not for: style seul (deslop/score-slop-diff) ni vulnérabilités (revue-securite-diff-introduite)."
---

# Revue de diff — bugs, régressions, invariants

Méthode originale Muse, inspirée fonctionnellement des agents de revue
hébergés (score + findings à chaque push) mais exécutée localement, sans
compte ni service externe. Le score ne remplace jamais les findings :
un score vert avec un finding bloquant ouvert = **bloqué**.

## Entrées obligatoires

1. Base et tête explicites (`git diff <base>...<tête>`), jamais « le dernier
   changement » flou. Diff vide ou base introuvable = arrêt, pas de verdict.
2. Intention du changement (issue, demande utilisateur, message de commit).
   Sans intention, le dire et limiter le verdict à la correction interne.
3. Inventaire : `python3 scripts/diff-inventory.py <base> <tête>` dans le repo
   (fichiers, churn, zones à risque, tests touchés). Lire le diff entier des
   fichiers à risque, pas seulement les statistiques.

## Invariants à extraire avant de juger

Lister, depuis le code existant (pas depuis le diff), ce qui ne doit jamais
casser : contrats d'API, formats de données, montants calculés côté serveur,
propriété des ressources, idempotence des paiements, ordre des écritures,
compatibilité des anciennes données. Chaque invariant reçoit un identifiant
I1, I2… et la preuve (fichier:ligne) où il est garanti aujourd'hui.

Exemples par repo de l'utilisateur :
- [chaîne] : clé fournisseur côté serveur uniquement, appels d'outils via l'API
  Responses, aucun secret dans le navigateur ni les logs.
- [boulangerie] / concours : prix et totaux recalculés serveur, commande ou
  inscription jamais confirmée sans paiement vérifié, admin non exposé.
- DOXAMI : code de réinitialisation haché, expirant, à usage unique,
  jamais renvoyé par l'application.

## Chasse aux régressions (dans cet ordre)

1. **Chemins supprimés ou court-circuités** : condition inversée, retour
   anticipé ajouté, gestion d'erreur retirée, valeur par défaut changée.
2. **Bords** : zéro, vide, null, maximum, doublon, double clic, rejeu réseau,
   fuseau horaire, arrondi monétaire, texte très long, accents/Unicode.
3. **État et concurrence** : écritures non atomiques, cache non invalidé,
   course entre deux requêtes, migration sans retour arrière.
4. **Contrats** : signature, schéma, événement ou format de fichier modifié
   sans mise à jour de tous les consommateurs (chercher les usages, pas
   seulement les fichiers du diff).
5. **Tests** : le diff touche du comportement sans test ajouté/adapté =
   finding au moins moyen. Un test qui ne peut pas échouer (assertion
   tautologique, mock du sujet testé) ne compte pas comme couverture.

## Preuve exigée par finding

Chaque finding contient : sévérité (bloquant/majeur/mineur), fichier:ligne,
scénario concret d'entrée → sortie fausse, invariant ou intention violé,
correction suggérée minimale. Pas de scénario reproductible = pas de finding,
juste une question. Ne jamais inventer un comportement non lu dans le code.

## Seuils de verdict

- **BLOQUÉ** : ≥1 bloquant, ou ≥2 majeurs, ou build/typecheck/tests rouges,
  ou invariant I* sans preuve de maintien.
- **CORRECTIONS REQUISES** : 1 majeur ou ≥3 mineurs du même thème.
- **PRÊT** : aucun bloquant/majeur, tests verts exécutés (commande + résultat
  cités), invariants vérifiés un par un.
- Confiance 0–100 rapportée à part, jamais moyennée avec la sévérité :
  confiance <70 impose une relecture humaine même si le verdict est PRÊT.

## Boucle de correction

Après chaque correction poussée, relire **le diff net complet** (base→nouvelle
tête), pas seulement le dernier commit : une correction peut réintroduire un
défaut retiré plus tôt. Un finding ne se ferme que sur preuve (test vert ou
lecture du code corrigé), jamais sur promesse. Deux boucles sans progrès sur
le même finding = escalade à l'utilisateur avec les options.

## Rapport (gabarit)

```
Verdict: BLOQUÉ|CORRECTIONS REQUISES|PRÊT — confiance NN/100
Base→tête: <refs> · fichiers: N · +A/−D lignes · tests: <commande, résultat>
Invariants: I1 maintenu (preuve) · I2 cassé (finding F1)…
Findings: [sévérité] fichier:ligne — scénario — correction minimale
Non vérifié: <ce qui n'a pas pu être exécuté, et pourquoi>
```

## Pièges

- Relire seulement les fichiers modifiés : les régressions vivent souvent
  chez les consommateurs non modifiés.
- Confondre « ça compile » et « c'est correct » : les bugs de bord compilent.
- Laisser le score décider : toujours lire les findings d'abord.
