---
name: suivi-usage-limites-agent
description: "Use when: avant un gros chantier, estimer si le contexte et les quotas tiendront — contexte en pourcentage quand une jauge réelle existe, fenêtres 5 h / 7 jours quand le fournisseur les expose, projection du point de blocage, alerte précoce et plan B quotas (chaîne vidéo gratuite Flow, Vids, LoreMotion). Not for: auditer l'historique ccusage (claude-usage-analyst), calibrer un quota en dollars (ai-quota-calibrator), ni lire le quota Claude/Codex restant via son endpoint (subscription-quota-check)."
---

# Suivi d'usage et limites de l'agent

## Principe : mesurer ce qui existe, ne rien inventer

Muse n'expose pas, à connaissance vérifiée, d'anneaux d'interface temps
réel ni de jauges natives « fenêtre 5 h / 7 jours » lisibles par l'agent.
La compaction automatique, la mémoire durable et les subagents sont les
mécanismes natifs de tenue longue. Toute valeur d'usage annoncée doit
venir d'une source nommée : jauge du fournisseur, message d'erreur de
quota, compteur d'un outil, ou estimation explicitement étiquetée comme
estimation. Un pourcentage sans source est une invention : interdit.

## Les trois réservoirs à surveiller

1. **Contexte de la conversation** : ce qui est chargé maintenant.
   Signes indirects : conversation très longue, gros fichiers lus,
   compaction déjà survenue. Quand une jauge réelle existe (autre
   harness, barre de statut), la lire et la citer avec son heure.
2. **Fenêtres de quota fournisseur** : certains abonnements rationnent
   par fenêtre glissante (par exemple 5 heures) et par semaine
   (7 jours). Ne les mentionner que si le fournisseur ou son outil de
   lecture les expose réellement pour le compte concerné ; sinon dire
   « fenêtre non exposée ici » plutôt que transposer les règles d'un
   autre produit.
3. **Quotas d'outils tiers** : crédits vidéo, générations par jour,
   appels API. Ce sont souvent eux qui bloquent en premier dans les
   chantiers média. Les vérifier avant de promettre un livrable.

## Avant un gros chantier : projection du blocage

- Découper le chantier en étapes et estimer le coût de chacune :
  lectures de fichiers, générations, rendus, allers-retours probables.
- Identifier l'étape qui épuise en premier chaque réservoir, et à quel
  moment approximatif le blocage surviendrait si on enchaîne sans pause.
- Vérifier les compteurs réels disponibles : crédits restants affichés
  par l'outil, quota du jour déjà consommé, heure de renouvellement
  connue par expérience documentée (par exemple crédits quotidiens
  renouvelés chaque jour pour certains services vidéo gratuits).
- Décider l'ordre d'exécution pour que les étapes irremplaçables
  passent avant les étapes refaisables, et que rien de coûteux ne soit
  lancé avant validation des entrées (script, image de base, voix).
- Annoncer la projection à l'utilisateur en une phrase : ce qui tient,
  ce qui risque de bloquer, et le plan B prévu. Pas de tableau de
  chiffres inventés.

## Alerte précoce pendant le chantier

- Signaler dès qu'un compteur réel passe sous le niveau nécessaire pour
  finir l'étape en cours, pas quand il tombe à zéro.
- Sur erreur de quota d'un fournisseur : c'est un arrêt dur pour ce
  fournisseur dans cette tâche. Ne pas réessayer en boucle, ne pas
  contourner par un autre endpoint ou un rythme plus lent. Rapporter
  le blocage, ce qui est déjà fait, et la reprise possible.
- Sur compaction ou conversation qui s'allonge : écrire l'état d'avancement
  dans un fichier workspace avant de continuer, pour que la reprise ne
  dépende pas de la mémoire de la conversation.
- Garder les gros résultats hors conversation dès le départ : voir la
  skill gros-resultats-hors-contexte.

## Plan B quotas déjà pratiqué : chaîne vidéo gratuite

Quand un outil vidéo épuise son quota, passer au suivant sans payer et
sans attendre, dans l'ordre éprouvé de ce workspace : Google Flow,
puis Google Vids, puis LoreMotion, puis les autres routes gratuites
sans filigrane vérifiées, et en dernier recours le motion design local
qui ne consomme aucun quota externe. Règles associées :

- Ne jamais payer ni engager un plan sans accord explicite nommant le
  service et le montant.
- Un outil non validé par un clip de test mesuré ne devient pas un
  maillon de la chaîne livrable ; il reste « à tester ».
- Noter chaque épuisement avec date et heure dans le journal du projet
  pour prévoir le renouvellement au lieu de le redécouvrir.
- Réserver les crédits rares (voix premium, lip-sync) aux étapes
  validées ; ne jamais ré-enregistrer une voix coûteuse pour un essai.

## Ce qu'il faut rapporter

- La source de chaque chiffre : jauge lue, compteur d'outil, erreur
  reçue, ou estimation assumée comme telle.
- L'heure de lecture et le compte concerné quand il est connu.
- La conséquence réelle observée : limite temporaire, verrouillage ou
  suspension — sans dramatiser ni minimiser au-delà de la preuve.
- L'alternative concrète : attendre le renouvellement à telle heure
  connue, basculer sur tel outil de la chaîne, ou réduire le périmètre.

## Pièges

- Transposer les fenêtres 5 h / 7 j d'un produit à un autre qui ne les
  expose pas.
- Sonder un endpoint de quota en boucle : la sonde elle-même peut être
  limitée et servir ensuite des chiffres périmés en toute confiance.
- Promettre un livrable complet avant d'avoir vérifié le compteur de
  l'étape la plus coûteuse.
- Confondre contexte plein (compaction, gérable) et quota épuisé
  (blocage fournisseur, attente ou plan B).
