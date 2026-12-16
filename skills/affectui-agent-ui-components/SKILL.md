---
name: affectui-agent-ui-components
description: Choose, audit and wire free MIT affectUI React components (agent tool calls, approvals, decision inbox, thinking states, chat actions) into Richo, ClientPlus or another React 19 app, in the clean white/beige style, without Pro items, accounts or blind installs. Use when the user mentions affectUI, or an AI/agent interface needs readable run, tool-call, approval or waiting states.
---

# affectUI — composants agent gratuits, en sécurité

Skill originale adaptée de la documentation publique d'affectUI
(https://affectui.com , https://github.com/flohoeller/affectui , vérifié
2026-12-15, commit b6dd82b). Le dépôt public est sous licence MIT
(Copyright Florian Höller) : les fichiers qui s'y trouvent peuvent être
copiés/modifiés, y compris commercialement, en conservant l'avis MIT.
Le reste du catalogue (affectUI Pro, achat unique annoncé dès 249 $ sur le
site) n'est PAS dans le dépôt : ne jamais le copier, le deviner ni le
reconstruire depuis les aperçus. Aucun compte, aucun paiement, aucune clé.

## Ce que c'est vraiment

- 75 items gratuits annoncés ; le dépôt contient 51 composants uniques
  (102 fichiers : style classique + style « clean »), 2 blocks, 4 effets
  motion, 17 illustrations.
- Chaque item = un seul fichier `.tsx`, styles inclus, pas de Tailwind ni
  de librairie d'animation. React 19 requis.
- Audit statique du 2026-12-15 : les seuls imports réels des composants
  sont `react` (les mentions Hugeicons sont des commentaires/exemples) ;
  aucun `dangerouslySetInnerHTML`, `eval`, `child_process`, `fetch` ni
  accès stockage dans les composants. Re-vérifier à chaque nouvel item :
  un audit passé ne couvre pas un fichier futur.
- Composants agent réellement gratuits dans le dépôt : `tool-call-card`,
  `decision-inbox`, `thinking-loader`, `message-actions`, `email-draft`,
  `change-summary`, `progress-tracker`, `smart-recommendation`,
  `notification-stack`, `tips-panel`. Les vitrines Agent Tree / Trace
  Waterfall / Agent Inbox / Context Map / Agent Handoff sont Pro.
- Le reste est du SaaS générique utile : button, card, dialog, combobox,
  command-menu (via dropdown/filter), date-picker, otp-input, select,
  switch, segmented-control, skeleton, spinner, tree-view, etc.

## Règles d'installation (jamais aveugle)

1. Préférer la copie manuelle du fichier unique depuis le dépôt GitHub
   (lecture du code avant usage) plutôt que `npx shadcn@latest add <url>`
   qui exécute un CLI tiers et écrit dans le projet. Si le CLI shadcn est
   utilisé, d'abord ouvrir l'URL du registre `https://www.affectui.com/r/<slug>.json`,
   lire le contenu et ses dépendances déclarées, puis seulement lancer.
2. Ne jamais lancer `npx …@latest` sans avoir lu ce qu'il va écrire.
   Épingler les versions quand l'outil le permet.
3. Item Pro = arrêt : proposer l'équivalent gratuit le plus proche ou une
   implémentation maison. Ne jamais demander de clé d'accès dans le chat,
   ne jamais l'écrire dans un fichier commité.
4. Conserver l'avis de licence MIT dans le fichier copié ou dans un
   fichier NOTICE du projet.
5. Un seul style par application. Pour [nom] (Richo blanc/beige clair,
   glassmorphism givré ; dashboard VendPlus blanc ; [boulangerie]/ClientPlus
   fluidité d'abord) : style **clean** (`<slug>-clean`), jamais mélangé au
   classique dans le même écran.

## Choisir le bon composant (états agent)

- Attente courte (< ~1 s) ou optimiste : rien. Réponse en cours sans
  détail : `thinking-loader`. Chargement dans une mise en page connue :
  `skeleton` / shimmer.
- Appel d'outil : `tool-call-card` — une ligne lisible, dépliable pour
  l'entrée/sortie, état d'échec visible. Ne jamais afficher de jargon
  fournisseur ni de nom de modèle dans l'UI de Richo (règle [nom] :
  le code en arrière-plan, seul le résultat voulu devant).
- Décision humaine : `decision-inbox` (deux réponses rapides) pour une
  file de décisions ; pour une action irréversible, montrer cible,
  aperçu et conséquence avant Approuver/Refuser, et l'exécution reste
  côté serveur après validation — le composant ne fait qu'afficher.
- Brouillon à relire (email, message client ClientPlus) : `email-draft`
  avec édition avant envoi, jamais d'envoi automatique depuis le composant.
- « Ce qui a changé » (dashboard, rapport) : `change-summary`, chiffres
  réels uniquement — jamais de donnée de démonstration présentée comme
  réelle (règle dashboard VendPlus).
- Actions sur une réponse IA : `message-actions` (copier, régénérer,
  feedback) câblées sur de vraies fonctions, aucun bouton inerte.

## Câblage et adaptation [nom]

- Lire les props réelles dans le fichier copié avant d'écrire le code
  d'appel ; ne jamais deviner une prop depuis le nom du composant.
- Données réelles uniquement : états loading / vide / erreur / succès
  branchés sur l'API du projet, pas de fausses traces d'agent.
- Thème : aligner fond blanc/beige clair, bordures fines, rayon unique,
  accent unique du projet ; vérifier que le mode sombre intégré
  (classe `dark` / `data-theme="dark"`) ne casse pas le thème clair.
- Motion : les morphs et révélations doivent respecter
  `prefers-reduced-motion` (annoncé intégré — le vérifier dans le fichier)
  et rester fluides sur Android bas de gamme ; couper toute animation qui
  fait chuter le scroll.
- Zéro débordement : tester 320 / 360 / 390 / 768 / 1440 px, longs noms,
  emails et montants FCFA ; le texte tapé et l'autofill restent lisibles ;
  chaque panneau a un retour clair.
- Accessibilité : vrais boutons, labels, navigation clavier et régions
  live annoncés — les vérifier au clavier, pas sur parole.

## Vérification avant de livrer

- [ ] Item confirmé gratuit (présent dans le dépôt public), licence MIT conservée
- [ ] Fichier lu en entier ; imports = react (+ dépendances déclarées assumées)
- [ ] Aucun appel réseau, secret ou télémétrie ajouté par le composant
- [ ] Props vérifiées dans le source, données réelles, états couverts
- [ ] Style clean unique, thème blanc/beige respecté, zéro overflow mesuré
- [ ] Build/typecheck du projet hôte passé et rendu réel regardé
      (mobile + desktop) avant d'annoncer « vérifié »

## Limites honnêtes

- Test local du 2026-12-15 : audit statique seulement (imports, motifs
  dangereux, licence). Le code cloné n'a pas été exécuté/buildé dans
  cette session (contrôle de risque d'exécution) : le premier usage réel
  doit passer par le build du projet hôte et un rendu regardé.
- React 19 seulement ; ne pas forcer dans un projet React 18 ou non-React
  ([boulangerie] site statique : recopier le motif visuel en CSS maison plutôt
  qu'importer le composant).
- Le MCP affectUI et `llms.txt` sont optionnels ; ne connecter aucun MCP
  tiers sans accord explicite.
