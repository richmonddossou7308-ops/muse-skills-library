---
name: porte-fusion-revue-agents
description: "Use when: orchestrer revue code + sécurité + slop en porte de fusion/déploiement avec seuils, boucle de correction et stabilité des verdicts, pour [chaîne], [boulangerie], concours ou DOXAMI. Not for: une seule revue isolée (utiliser la skill dédiée)."
---

# Porte de fusion par revue d'agents

Transposition locale et originale du principe « scores + findings + porte
de fusion » : trois revues indépendantes sur le même diff net, une décision
unique, aucune fusion tant qu'un seuil bloquant tient. Sans plateforme
hébergée : les revues tournent en sous-agents ou en passes séparées, les
rapports vivent dans le workspace.

## Déclenchement

À chaque demande de fusion, déploiement ou « c'est prêt ? » sur un changement
de code. Entrées : base, tête, intention, repo et niveau d'enjeu
(production avec paiement/utilisateurs réels = enjeu haut par défaut :
[boulangerie], concours d'éloquence, DOXAMI ; [chaîne] en construction = moyen,
haut dès qu'une clé réelle ou des utilisateurs sont branchés).

## Les trois passes (indépendantes)

1. `revue-diff-invariants-regressions` → verdict + confiance + findings.
2. `revue-securite-diff-introduite` → verdict delta + findings.
3. `score-slop-diff` → petit/moyen/grand + signaux.
Chaque passe lit le diff net complet sans voir les conclusions des autres
(éviter l'ancrage) ; l'orchestrateur fusionne ensuite. Ajouter les preuves
machine : build, typecheck, tests, lint — commandes et résultats cités,
jamais « ça passe » sans sortie.

## Seuils de la porte

- **Fermée** si : un finding critique/élevé sécurité, un bloquant code,
  slop GRAND, tests rouges, ou confiance code <70 sans relecture humaine.
- **Fermée aussi** si slop MOYEN sur un repo en production, ou finding
  sécurité moyen sans acceptation écrite de l'utilisateur.
- **Ouverte** seulement si : aucun bloquant, slop petit (ou moyen accepté
  hors production), preuves machine vertes, findings restants listés avec
  propriétaire et échéance.
- Le score/confidence ne compense jamais un finding : lire les findings
  d'abord, le chiffre ensuite. Un verdict vert contredit par ses propres
  findings vaut verdict rouge.

## Boucle de correction

1. Transmettre les findings tels quels à l'agent ou la personne qui corrige :
   sévérité, fichier:ligne, scénario, correction minimale.
2. Après chaque poussée de correction, relancer les passes concernées sur
   le diff net complet (pas le seul commit de correction).
3. Un finding se ferme sur preuve rejouée (test, scénario refusé, churn
   retiré), jamais sur déclaration.
4. Stabilité : si le même diff re-noté oscille (ouvert/fermé sans changement
   de code), la porte reste fermée et l'instabilité est rapportée — un
   verdict instable n'est pas un feu vert.
5. Trois boucles sans fermeture du même finding = arrêt et escalade :
   options chiffrées (réduire le périmètre, découper, accepter le risque
   par écrit) présentées à l'utilisateur.

## Journal de porte

Une ligne par passage dans `hidden_files/` ou le journal du projet :
date, repo, base→tête, verdicts des trois passes, findings ouverts/fermés,
décision, qui a accepté un risque éventuel. Ce journal alimente
`insights-agents-tokens-flux` (tokens par finding fermé, part de reprise).

## Rapport de décision (gabarit)

```
Porte: OUVERTE|FERMÉE — repo, base→tête, enjeu
Code: verdict (confiance) · Sécurité delta: verdict · Slop: P/M/G
Preuves machine: <commandes, résultats>
Findings bloquants: … · Findings acceptés: … (par qui, échéance)
Prochaine action: fusionner|corriger F1…|escalade options
```

## Règles dures

- Jamais de déploiement production avec porte fermée, même « juste un petit
  changement » : un petit diff de paiement ou d'auth est un gros enjeu.
- Jamais d'acceptation de risque implicite : elle est écrite, datée, nommée.
- Ne pas relancer les passes en boucle pour « obtenir un vert » sans
  changement de code ; noter l'oscillation au journal.
- Les secrets aperçus pendant une passe suivent la règle de rotation
  immédiate de la revue sécurité, avant toute autre étape.
