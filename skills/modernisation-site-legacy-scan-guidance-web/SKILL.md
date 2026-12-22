---
name: modernisation-site-legacy-scan-guidance-web
description: "Use when modernising an existing website's front-end code with GoogleChrome Modern Web Guidance: run its legacy-scan read-only first, translate findings into client impact and change risk, then fix one point at a time with Git checkpoints and phone-width verification, preferring native platform features over extra JavaScript libraries. Covers install routes for coding agents, telemetry opt-out, licence split (Apache-2.0 code, CC BY 4.0 guides), and the scanner's partial coverage. Not for visual redesign or animation direction (modern-web-design, routeur-animations-wow-web-budgets), not for backend or hosting choice, not for sites without source code access."
---

# Modernisation d'un site existant avec Modern Web Guidance

## Principe
Un agent de code a appris sur des années de code publié, souvent ancien.
Modern Web Guidance (équipes Chrome, Edge, Firefox, MDN) lui donne les
méthodes web actuelles avant qu'il écrive, et un scanner qui repère les
anciennes méthodes déjà présentes dans un site. On s'en sert comme d'un
audit de modernisation, pas comme d'une refonte visuelle.

## Faits vérifiés (18 déc. 2026)
- Dépôt officiel : github.com/GoogleChrome/modern-web-guidance.
- Licence partagée : code et CLI Apache-2.0, fiches guides CC BY 4.0
  (crédit si on redistribue les fiches). Gratuit, pas de version payante.
- Il faut Node 22 ou plus et le code source du site. Un site hébergé sans
  code accessible (constructeur fermé) ne peut pas être scanné.
- Télémétrie anonyme possible côté outil : proposer de la couper
  (DISABLE_TELEMETRY=1) et ne le faire qu'avec l'accord de l'utilisateur.

## Protocole
1. **État des lieux sans rien modifier** : système, version de Node,
   stack du site, présence de Git et arbre propre. Si Git manque, proposer
   de l'initialiser avant tout changement.
2. **Scan en lecture seule** dans le dossier du site :
   `npx modern-web-guidance@latest legacy-scan .`
   Le scan ne modifie rien. Ne jamais lancer un `npx` d'un nom non vérifié :
   vérifier que le paquet est bien celui du dépôt officiel.
3. **Tableau de tri** pour chaque point : ce qui date en mots simples,
   fichier concerné, effet client (vitesse téléphone, clavier, lecteur
   d'écran), risque du changement (aucun, faible, à tester). Chercher la
   méthode actuelle dans le guide (commande search de l'outil) plutôt que
   d'improviser.
4. **Un point à la fois**, du plus utile et moins risqué au plus délicat :
   annoncer le changement en une phrase, accord, modification, vérification
   réelle (desktop et largeur téléphone, formulaires remplis, navigation
   clavier), commit Git séparé pour pouvoir revenir en arrière.
5. **Bilan final** : ce qui a changé, ce qui reste, et la consigne à donner
   pour les prochains sites (construire avec les règles actuelles dès le
   départ). Ne rien déployer sans accord explicite.

## Limites honnêtes
- Le scanner ne couvre qu'une partie des guides, ceux avec règles
  déterministes (environ un cinquième du corpus) : c'est une alarme, pas
  une inspection complète. Un scan propre ne prouve pas un site moderne.
- Les chiffres d'évaluation publiés par Google (forte hausse des bonnes
  pratiques avec le guide) viennent de ses propres applis d'essai : les
  citer comme tests de l'éditeur, jamais comme garantie sur le site visé.
- Front-end uniquement : ni backend, ni CI, ni hébergement.
- Fonctions navigateur encore expérimentales : repli léger pour vieux
  navigateurs, et jamais activées sans accord.

## Application aux sites de [nom]
- Candidats naturels : [studio], [boulangerie], Concours, ClientPlus,
  dans leurs routines d'amélioration quotidienne, un point par passe,
  sans toucher logo, fond ni identité validés.
- Priorité mobile bas de gamme : chaque modernisation doit alléger ou
  fluidifier, jamais alourdir. Zéro débordement 320-1440 px revérifié,
  verre dépoli blanc sans contour doré inchangé.
- Le lien direct du site est renvoyé après chaque passe déployée, avec la
  liste des points corrigés et ceux restants.

## Checklist avant de conclure
- Scan lancé en lecture seule, sortie réelle lue, pas supposée.
- Chaque point corrigé vérifié sur le site réel, téléphone inclus.
- Commits séparés et réversibles, rien déployé sans accord.
- Couverture partielle du scanner dite honnêtement.
- Télémétrie : choix de l'utilisateur respecté et consigné.
