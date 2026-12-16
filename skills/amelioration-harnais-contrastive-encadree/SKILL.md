---
name: amelioration-harnais-contrastive-encadree
description: "Use when: améliorer le harnais d'un agent (consignes, garde-fous, mémoire, skills, scripts, sous-agents, hooks) par essais contrastifs A/B sur la même tâche sans réponse de référence, façon Harness² Propose-Probe-Compose, puis consigner les leçons prouvées dans une bibliothèque d'expérience relue avant la tâche suivante. Not for: auto-modification déployée sans tests ni validation humaine, réentraînement de modèle, ni boucle autonome sur données clients."
---

# Amélioration contrastive du harnais, encadrée

Méthode inspirée de la recherche Harness² (Google Research, arXiv 2610.14224, code Apache-2.0, produit non officiellement supporté) : le modèle reste figé, seuls les fichiers autour de lui changent. Ici, la méthode est réécrite avec les garde-fous de [nom] ; aucun code amont n'est copié ni exécuté.

## Principe

Un agent = modèle figé + harnais éditable en huit pièces : prompt système, garde-fous, mémoire, consignes d'outils, skills, scripts, sous-agents, plugin/hooks. Améliorer l'agent sans toucher aux poids = éditer ces fichiers, chaque édition étant un diff lisible et réversible.

Deux niveaux, jamais confondus :

1. **Niveau tâche** : raffiner le harnais pour la tâche en cours par un pas contrastif.
2. **Niveau amélioration** : extraire les leçons prouvées du pas et les verser dans une bibliothèque relue avant de raffiner la tâche suivante. Chaque tâche repart du harnais de base ; ce sont les leçons qui persistent, pas les réglages d'une tâche.

## Le pas contrastif (Propose, Probe, Compose)

1. **Référence** : exécuter la tâche avec le harnais de base, sur une copie, et garder entrées, sorties et journal.
2. **Proposer deux éditions séparées** : A, règle générale de méthode (planifier, vérifier, relire) ; B, consigne de domaine (étape, skill ou script métier). Quinze lignes maximum chacune, avec la raison écrite.
3. **Tester les deux** sur la même tâche, mêmes entrées, sessions neuves, copies séparées. Une seule exécution par version est un signal faible : refaire le test avant de garder une règle qui compte.
4. **Composer** : ne garder que les lignes dont l'effet se voit dans les essais. Sans preuve visible, garder le harnais de base. Le contraste comportemental n'est pas une preuve de justesse : sans réponse de référence, un juge peut préférer la mauvaise sortie.
5. **Consigner la leçon** seulement si prouvée, en quatre lignes : situation, leçon, preuve observée, confiance. Sinon, rien n'entre dans la bibliothèque.

## Garde-fous obligatoires chez [nom]

- **Validation humaine avant déploiement** : aucune édition de harnais, skill ou mémoire ne part en production sans tests et accord. La porte d'admission des skills et la classification restent le chemin d'entrée de toute nouvelle skill.
- **Budget plafonné avant le premier essai** : la méthode multiplie les exécutions (référence + A + B + composition, environ 5 à 8 fois les tokens d'un passage simple pour un pas). Fixer un plafond en requêtes ou en coût, l'afficher, s'arrêter au plafond. Routes gratuites officielles d'abord, jamais de clé grise ni de rotation de clés.
- **Bac à sable et réseau restreint** : essais sur copies, aucun accès réseau illimité, aucun téléchargement de grille de notation ni de données tierces pendant l'essai, aucun document client sans accord explicite.
- **Réversibilité** : harnais de base versionné, diff relu ligne par ligne, retour arrière en une commande, journal daté des éditions gardées et rejetées.
- **Anti-dérive** : bibliothèque de leçons relue et élaguée, leçons contradictoires arbitrées par un nouvel essai, jamais d'empilement aveugle de règles ; une leçon d'une tâche ne devient règle générale qu'après preuve sur une deuxième tâche du même domaine.
- **Sécurité** : les garde-fous et surfaces verrouillées (secrets, paiements, validation) ne font jamais partie des pièces éditables par la boucle.

## Application Richo et bibliothèque de skills

- Richo : exécutant gratuit au quotidien, éditeur plus fort seulement aux décisions, essais contrastifs sur tâches répétées (document, mini-site, réponse type) avec quotas affichés ; les leçons prouvées entrent dans la mémoire structurée, pas dans le code déployé sans revue.
- Skills : une skill candidate se teste contre la voisine existante sur la même tâche avant admission ; le contraste documente le recouvrement réel au lieu de le deviner.
- Mesure avant/après obligatoire : qualité jugée sur critères écrits avant l'essai, coût en requêtes, temps, régressions sur les tâches voisines.

## Limites à dire avant de commencer

- Gains publiés par les auteurs sur bancs publics, modèle faible gagnant le plus ; pas une garantie sur les tâches de [nom].
- Sans vérificateur, la sélection peut garder la moins bonne sortie ; l'humain qui connaît la bonne réponse reste le juge final quand elle existe.
- Coût réel multiplié ; sur quotas gratuits, un pas contrastif peut épuiser le secours du jour.

## Protocole d'un essai, pas à pas

1. Choisir une tâche répétée et bornée, avec entrées figées et résultat de référence conservé.
2. Écrire les critères de jugement avant tout essai : exactitude, complétude, format, coût, temps.
3. Copier le projet ou le harnais de base ; ne jamais tester sur l'original ni sur la production.
4. Exécuter la référence et journaliser requêtes consommées, durée et écarts observés.
5. Rédiger l'édition A (méthode générale) et l'édition B (domaine), séparées, courtes, motivées.
6. Exécuter A et B sur copies distinctes, sessions neuves, mêmes entrées, même budget.
7. Comparer les trois résultats critère par critère, sans décider avant d'avoir tout lu.
8. Composer : garder uniquement les lignes dont l'effet est visible et répété.
9. Rejouer la version composée une seconde fois ; un succès unique peut être un hasard.
10. Verser la leçon prouvée dans la bibliothèque, avec preuve et niveau de confiance.
11. Relire la bibliothèque avant la tâche suivante du même domaine ; élaguer ce qui contredit.
12. Journaliser aussi les éditions rejetées et la raison, pour ne pas les reproposer en boucle.

## Critères d'acceptation d'une leçon

- Effet visible sur le critère visé, pas seulement un ton plus agréable.
- Aucune régression sur les autres critères ni sur une tâche voisine de contrôle.
- Coût supplémentaire mesuré et accepté : requêtes, temps, complexité ajoutée au harnais.
- Règle formulée de façon testable : situation déclenchante, action, résultat attendu.
- Portée honnête : tâche unique, domaine, ou générale seulement après deuxième preuve.
- Aucune leçon ne contourne un garde-fou, un consentement, un plafond de dépense ou une validation.

## Anti-modèles à refuser

- Boucle autonome qui édite ses propres consignes en production sans revue ni journal.
- Sélection par un juge modèle seul sur des sorties sans réponse connue, présentée comme vérité.
- Bibliothèque de leçons qui grossit sans élagage jusqu'à contredire le harnais de base.
- Essais sur données clients, secrets ou comptes réels pour « apprendre plus vite ».
- Budget ouvert : chaque pas contrastif coûte plusieurs exécutions, le plafond se fixe avant.
- Réseau illimité pendant l'essai, qui laisse l'agent chercher la réponse ou la grille dehors.
- Édition des surfaces verrouillées : sécurité, paiement, consentement, validation humaine.

## Exemples d'application encadrée

- Richo, tâche document : A impose un plan avant rédaction, B impose la structure métier du document ; garder ce qui réduit les reprises mesurées.
- Richo, mini-site : A impose relecture du rendu, B impose les règles anti-slop du projet ; juger sur débordement, fluidité et contenu exact.
- Bibliothèque de skills : candidate contre voisine sur la même tâche, contraste versé au dossier d'admission.
- Série vidéo : A impose contrôle image par image, B impose la bible personnage ; juger sur défauts relevés, pas sur impression.
