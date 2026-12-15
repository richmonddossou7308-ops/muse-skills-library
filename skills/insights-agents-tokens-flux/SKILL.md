---
name: insights-agents-tokens-flux
description: "Use when: mesurer l'activité des agents et leur consommation de tokens par tâche/activité/modèle, comparer au travail produit (lignes, findings fermés) et repérer les dérives. Not for: facturation officielle d'un fournisseur ni surveillance de personnes."
---

# Insights agents — activité, tokens, flux de développement

Objectif : savoir où part l'effort des agents, pas seulement combien.
Méthode locale originale : un registre simple, tenu au fil des tâches,
agrégé par script. Aucun compte, aucune télémétrie envoyée nulle part ;
les chiffres restent dans le workspace de l'utilisateur.

## Registre d'activité (source de vérité)

Un fichier CSV ou JSONL par projet, une ligne par tâche d'agent :
`date, projet, tache, agent, modele, activite, tokens_entree, tokens_sortie,
lignes_changees, findings_ouverts, findings_fermes, resultat`.
Activités fermées (ne pas inventer de nouvelles étiquettes en cours de route) :
`exploration` (lecture/recherche), `production` (écriture de code/contenu),
`verification` (tests, relecture, QA), `reprise` (correction après revue),
`coordination` (planification, rapports, relances).
Quand le fournisseur ne donne pas les tokens exacts, estimer et marquer
`estimation=oui` : ne jamais présenter une estimation comme une mesure.

## Agrégation

`python3 scripts/token-ledger.py registre.csv` produit : totaux par activité,
par modèle et par projet, part de reprise, tokens par ligne changée,
tokens par finding fermé, tâches les plus coûteuses. Options `--depuis` et
`--projet` pour fenêtrer. Sortie texte lisible + `--json` pour archivage.

## Lectures qui comptent

1. **Part de reprise** = tokens `reprise` / total. Seuil d'alerte : >25 %
   sur une semaine de tâches comparables → la production part trop vite
   sans spécification ; renforcer la consigne ou la revue amont.
2. **Exploration excessive** : >40 % en exploration sur un repo connu →
   documentation/index du repo insuffisants, ou tâche mal cadrée.
3. **Tokens par ligne changée** : comparer seulement des tâches de même
   nature (correctif vs fonctionnalité vs contenu). Un écart ×3 par rapport
   à la médiane du projet mérite une explication écrite, pas un blâme.
4. **Tokens par finding fermé** : mesure le coût réel de la boucle de revue ;
   s'il monte, les findings sont mal formulés ou les corrections tâtonnent.
5. **Dérive modèle** : même activité, coût par résultat qui change après un
   changement de modèle/effort → décider sur les chiffres, pas au ressenti.
6. **Tâches sans résultat** : tokens dépensés, `resultat=abandonne|bloque` ;
   les lister avec la cause (quota, accès, spécification) pour ne pas les
   repayer à l'identique.

## Comparaison honnête

- Comparer à périmètre égal : même projet, même type de tâche, fenêtre
  déclarée. Une semaine de vidéo ne se compare pas à une semaine de code.
- Rapporter les lignes changées nettes, pas le churn brut gonflé par du
  formatage ; exclure fichiers générés et verrous de dépendances.
- Les tokens d'un agent de revue comptent dans `verification`, ceux de
  l'agent qui corrige dans `reprise` : ne pas les mélanger.
- Ne jamais classer des personnes ; on optimise un flux, pas des individus.

## Application aux projets de l'utilisateur

- [chaîne] : suivre le coût par fonctionnalité livrée et la part de reprise
  après revue ; décider où un modèle plus léger suffit.
- [boulangerie]/concours : coût par déploiement vérifié, reprises après QA mobile.
- Séries/contenus : tokens par épisode publié, exploration vs production.
- Concours/hackathons : coût par soumission, tâches abandonnées et causes.

## Rapport périodique (gabarit)

```
Période: <dates> · projet: <nom> · tâches: N (dont abandonnées: K)
Tokens: total T (mesurés M / estimés E) — par activité: …
Reprise: X % (alerte >25 %) · Exploration: Y % (alerte >40 %)
Efficacité: tokens/ligne nette, tokens/finding fermé, médiane du projet
Dérives: <écarts ×3 expliqués> · Décisions: <changements de flux adoptés>
```

## Pièges

- Registre rempli après coup de mémoire : noter à la fin de chaque tâche.
- Optimiser les tokens au détriment du résultat : un épisode publié ou un
  bug fermé vaut plus qu'une économie de jetons.
- Confondre baisse de tokens et progrès si la qualité baisse en parallèle :
  toujours lire avec findings fermés et résultats.
