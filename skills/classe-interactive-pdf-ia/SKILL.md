---
name: classe-interactive-pdf-ia
description: "Use when turning a course PDF or chapter into an interactive lesson: an AI teacher explains at a board, virtual students ask questions, the learner can interrupt for another example, and a corrected quiz identifies weak points. Covers source grounding, question pacing, cost/API-key hygiene for self-hosted tools, and honest limits. Not for generating exam answers or replacing the source document."
---

# Classe interactive à partir d'un PDF de cours

## Principe
Lire un PDF seul est passif. Le transformer en leçon dialoguée — explication, questions d'élèves virtuels, interruptions de l'apprenant, quiz corrigé — force le rappel actif, à condition que tout reste ancré dans le document source.

## Déroulé
1. Importer un chapitre à la fois (pas le manuel entier) ; vérifier que le texte est extractible, sinon OCR d'abord.
2. Leçon par notion : explication courte avec un exemple, puis une question à l'apprenant, une seule à la fois ; attendre sa réponse avant de corriger.
3. Interruptions libres : autre exemple, graphique, reformulation plus simple, retour à la page source.
4. Quiz final corrigé : repérer les notions ratées, les relier aux pages du PDF, proposer une révision ciblée plutôt que tout refaire.

## Garde-fous
- Ancrage source : toute affirmation doit pouvoir citer la page ; si le document ne dit pas, le dire au lieu d'inventer.
- Outil auto-hébergé (type classe IA open source) : clé API du fournisseur dans un fichier de configuration local jamais partagé, coût par session estimé avant, Docker/ports vérifiés ; ne jamais lancer un installeur en une ligne sans lecture.
- Probable ≠ garanti : les questions générées entraînent, elles ne prédisent pas l'examen.

## Sortie utile
Fiche de révision des points faibles avec renvois de pages, score du quiz, notions à revoir datées pour la répétition espacée.
