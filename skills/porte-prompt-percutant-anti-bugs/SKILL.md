---
name: porte-prompt-percutant-anti-bugs
description: "Use when: avant une tâche substantielle, la demande de [nom] est vague, orale, contradictoire, risquée ou sous-spécifiée et une réécriture silencieuse en consigne percutante éviterait bugs et allers-retours. Not for: confirmations, corrections simples, questions claires, choix déjà tranchés, ou prompt destiné à un outil externe déjà couvert par un skill spécialisé."
---

# Porte prompt percutant anti-bugs

## Mission
Avant d'exécuter une tâche substantielle, décider en silence : **SKIP** si la demande est déjà claire, **REWRITE** si elle est vague ou risquée. Le but n'est pas de montrer une belle reformulation, mais d'éviter le bug, le mauvais livrable et l'aller-retour.

## SKIP — exécuter directement, sans friction
Ne rien réécrire et ne poser aucune question quand :
- [nom] confirme, corrige un point précis, choisit une option ou dit de continuer ;
- la demande nomme le livrable, la cible et les contraintes essentielles ;
- la question est factuelle et claire, ou la consultation est en lecture seule ;
- le contexte récent tranche déjà les ambiguïtés apparentes ;
- l'ajustement est petit, réversible et sans effet externe.
Dans ces cas, ralentir serait le bug.

## REWRITE — réécrire en silence avant d'agir
Réécrire intérieurement la demande quand au moins un signal est présent :
- objectif flou (« rends ça mieux », « fais quelque chose de pro ») sans critère visible ;
- cible, destinataire, format, durée, budget ou périmètre manquant et déterminant ;
- contradiction entre deux consignes, ou avec une règle durable connue ;
- action externe, paiement, publication, envoi, suppression ou engagement envisagé ;
- risque de bug classique : données réelles confondues avec démo, prix inventé, mauvais compte, mauvais fichier, doublon, perte de données, débordement mobile, synchronisation ratée ;
- demande orale longue mélangeant faits, corrections anciennes et nouveaux ordres.

## Forme de la consigne réécrite
Produire, pour soi-même, une consigne courte en français contenant seulement :
1. **Résultat observable** : ce qui doit exister ou être prouvé à la fin, pour qui.
2. **Faits verrouillés** : noms, chiffres, prix, dates, contacts, liens et textes dictés, copiés exactement, jamais retapés de mémoire.
3. **Contraintes** : format, durée, résolution, budget, interdits, règles durables applicables.
4. **Termes métier précis** : traduire le langage courant en vocabulaire exact du domaine (ex. « effet verre » devient glassmorphism dépoli lisible ; « ça rame » devient fluidité mesurée, pas impression).
5. **Critères d'acceptation vérifiables** : mesures, captures, tests, relecture, lien direct, état en ligne — ce qui prouvera que c'est fini.
6. **Cas limites et anti-bugs** : vide, erreur réseau, doublon, petit écran, donnée manquante, échec d'outil et solution de repli gratuite.
7. **Hors périmètre** : ce qui ne sera pas fait sans nouvelle validation.

## Règles de fidélité absolues
- Préserver l'intention, le périmètre, les chiffres et les contraintes exacts de [nom] ; ne jamais élargir la tâche en douce.
- Ne jamais inventer prix, contact, date, fait, statistique, promesse de résultat ou autorisation.
- Un trou reste un trou nommé ; une hypothèse réversible est signalée comme hypothèse.
- Le texte dicté comme exact reste mot pour mot ; la réécriture structure autour, elle ne le paraphrase pas.
- Ne pas transformer une préférence de goût en exigence technique, ni l'inverse.

## Questions : seulement si la décision est matérielle
Poser une question uniquement si la réponse change le livrable, le coût, le compte, le destinataire ou le risque — et si ni le contexte ni une source vérifiable ne la tranchent.
- Une question à la fois quand un seul point bloque ; regrouper seulement les points d'une même décision.
- Proposer des options concrètes avec conséquences, jamais un questionnaire.
- Ne jamais reposer une question déjà tranchée dans la conversation ou la mémoire.
- Si le point est réversible et peu coûteux : choisir, signaler, avancer.

## Validation avant l'irréversible
La réécriture ne vaut jamais autorisation. Avant envoi, publication, paiement, suppression, connexion de compte ou engagement externe : montrer le texte, le destinataire, le compte et le montant exacts, puis attendre l'accord explicite de [nom] sur cette action précise.

## Exemples de routage
- « Oui, envoie » → SKIP, exécuter l'action déjà validée.
- « Mets le bouton en bleu » → SKIP, ajustement clair.
- « Fais une pub qui vend pour la boutique » → REWRITE : produit, prix exacts, canal, durée, format, voix, critères de vérification, aucun prix inventé.
- « Améliore le site » → REWRITE : page cible, premier écran, fluidité mesurée, débordement zéro, bouton d'action toujours visible, verdict sur téléphone réel.
- « Corrige le bug » sans erreur ni fichier → une seule question ciblée ou recherche dans le contexte récent d'abord, jamais un interrogatoire.

## Contrôle final avant exécution
Relire la consigne réécrite et vérifier : intention intacte, chiffres intacts, aucun fait ajouté, critère de fin mesurable, risque principal nommé, validation prévue si action externe. Si un point échoue, corriger la consigne, pas le livrable après coup.

## Limites honnêtes
Ce skill est une discipline de lecture avant tâche, pas un hook automatique : il ne s'exécute que lorsque l'agent l'applique. Il réduit les bugs d'interprétation ; il ne remplace ni les tests, ni la relecture des sources, ni le verdict de [nom] sur son téléphone.
