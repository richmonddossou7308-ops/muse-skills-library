---
name: scan-statique-skill-gate-admission
description: "Use when adding a static security scanner for agent skills/plugins to an admission gate (pattern categories for prompt injection, exfiltration, privilege escalation, supply chain, dangerous AST, taint tracking, MCP tool poisoning; risk score, SARIF/JSON output, baselines): disabling default LLM analysis that ships file contents to a provider, dependency-lookup data leaks, strict fail thresholds instead of lax default exit codes, false positives/negatives and non-English blind spots, pinned isolated installation. Not for the manual audit itself (see skill-security-auditor) and never as a substitute for reading the skill."
---

# Scan statique de skill dans la gate d'admission : filtre, pas juge

## Principe
Un scanner statique de skills lit le code et les instructions d'une skill
candidate sans jamais l'exécuter : motifs d'injection de prompt,
d'exfiltration, d'escalade de privilèges, d'appels dangereux, suivi de
flux de données, empoisonnement d'outils MCP, score de risque et rapport
structuré. Dans une bibliothèque de milliers de skills avec gate
d'admission, c'est un excellent premier filtre. Il ne remplace ni la
lecture humaine, ni le contrôle des doublons, ni la classification : un
score propre n'est pas une preuve de sécurité, un score sale n'est pas
une condamnation sans lecture des constats.

## Réglages obligatoires avant le premier scan
- **Analyse LLM désactivée** : beaucoup de scanners l'activent par défaut
  et envoient le contenu des fichiers au fournisseur configuré. Pour des
  skills tierces comme pour les siennes, scan local uniquement, aucune clé,
  aucun envoi externe sans accord explicite et connaissance du destinataire.
- **Fuites résiduelles** : même sans LLM, la vérification des dépendances
  peut envoyer noms et versions à une base de vulnérabilités publique.
  Choisir le mode hors ligne ou l'instantané local quand il existe, sinon
  accepter ce flux en connaissance de cause et le documenter.
- **Seuils stricts** : le code de sortie par défaut de certains scanners
  laisse passer des constats « prudence » sérieux. Configurer l'échec sur
  constats ou un seuil de score bas, et traiter tout constat critique
  comme bloquant jusqu'à lecture.
- **Baseline versionnée** : les faux positifs connus et justifiés sont
  enregistrés dans une baseline relue et versionnée, jamais supprimés en
  silence ; toute nouvelle entrée de baseline demande une justification.

## Limites à garder en tête
- **Faux négatifs** : exfiltration discrète, texte dans les images,
  binaires ou contenu chiffré, comportement à l'exécution : invisibles
  pour l'analyse statique. Les skills en langue autre que l'anglais sont
  souvent moins bien couvertes par les motifs.
- **Faux positifs** : une skill de sécurité légitime contient les mêmes
  mots qu'une skill malveillante. Lire chaque constat avant de refuser,
  et garder un second avis (audit manuel ou scanner maison) pour les cas
  limites.
- **Jeunesse de l'outil** : un scanner récent évolue vite ; épingler la
  version, suivre ses releases de sécurité, re-scanner l'échantillon de
  référence après chaque mise à jour.

## Intégration à la gate
1. Candidate en quarantaine, jamais installée avant le scan.
2. Scan statique local, seuils stricts, rapport JSON/SARIF conservé.
3. Lecture humaine des constats, contrôle des doublons et de la licence,
   classification et indexation si admise.
4. Installation isolée du scanner lui-même : c'est du code tiers avec
   dépendances natives, audit et accord explicite avant exécution, version
   épinglée, idéalement environnement isolé ou conteneur, scan en lecture
   seule.
5. Re-scan périodique d'un échantillon de la bibliothèque installée pour
   détecter ce que les anciens motifs manquaient.

## Pièges
- Brancher le scanner avec ses défauts et envoyer toute la bibliothèque à
  un fournisseur LLM sans s'en apercevoir.
- Faire du score un verdict automatique d'admission ou de refus.
- Scanner une skill en l'exécutant « pour voir » : jamais.
- Oublier que le scanner lui-même doit passer la gate qu'il sert.
