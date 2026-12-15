# Emil Kowalski Skills — Des interfaces qui ont l'air justes

Source : skills d'Emil Kowalski (github.com/emilkowalski/skills), « Skills for Designers and Engineers ». Emil Kowalski est un designer-ingénieur connu pour ses animations d'interface (Vaul, Sonner). Licence : voir le dépôt.

Utilise ces skills quand tu construis ou revois une interface : chaque détail compte — états pressé/survol, origine d'un popover, timing d'un tooltip, transitions contre keyframes, détails de glisser-déposer — et le goût est ce qui sépare un logiciel bon d'un logiciel qui a l'air juste.

## Les 22 sous-skills (dossier `skills/`)

- **ask-emil** — le routeur : demande quelle skill ou quel parcours convient à ta situation. Commence par celle-ci quand tu ne sais pas laquelle prendre.
- **emil-design-eng** — la philosophie de design-engineering d'Emil : le polissage des composants, les décisions d'animation, les détails invisibles qui font qu'un logiciel a l'air bien.
- **animate** — construire une animation de zéro, dans l'ordre qui décide si elle a l'air juste (faut-il animer, pourquoi, comment).
- **animate-expo** — les animations en React Native et Expo.
- **animation-performance** — garder les animations web dans le budget d'images : propriétés composites seulement, mouvement hors du thread principal quand la page est occupée.
- **animation-vocabulary** — glossaire inversé : une description vague d'une animation devient son terme exact.
- **apple-design** — l'approche d'Apple pour le design d'interface et le mouvement fluide et physique, traduite pour le web.
- **ask-sonner** — guide de Sonner, la bibliothèque de toasts React.
- **break-ui** — essayer de casser une interface avec des données pires cas (noms longs, e-mails incassables, champs manquants, zéro élément…).
- **choreograph** — coordonner plusieurs éléments qui s'animent ensemble : quoi bouge, dans quel ordre, combien ils se chevauchent, quoi reste immobile.
- **find-animation-opportunities** — chercher dans le code les endroits qui n'animent pas mais devraient, et rejeter tout ce qui ne devrait pas. Lecture seule, propose le mouvement avec des valeurs exactes.
- **fix-layout-shift** — trouver et corriger chaque saut de mise en page (contenu qui saute quand les polices, images ou données arrivent, bouton qui bouge juste avant le clic).
- **gestures** — glisser, balayer, feuilles qui suivent le doigt 1:1 et restent interruptibles.
- **improve-animations** — audit du code d'animation comme un conseiller motion senior, puis plans d'implémentation priorisés.
- **interrupt-ui** — rendre chaque animation interruptible : interrompre chacune à mi-chemin, trouver celles qui sautent, redémarrent, ignorent les clics ou bloquent la page, et les corriger.
- **learn-taste** — transformer les corrections de design d'une session en règles, avec leur pourquoi, dans DESIGN.md, une skill de projet ou un contrôle lint. Ne change jamais le code des composants, n'ajoute jamais une règle que l'utilisateur n'a pas exprimée.
- **mobile-native** — faire qu'une appli web ait l'air native sur téléphone (petits correctifs CSS et balises meta).
- **pick-ui-library** — choisir la bibliothèque pour une tâche frontend dans une liste choisie (primitifs, toasts, tiroirs, menus de commande, OTP, nombres, graphiques, virtualisation, glisser-déposer…).
- **prototype** — construire plusieurs versions vraiment différentes d'un élément d'interface, derrière un sélecteur visuel pour les comparer en direct.
- **remove-animations** — trouver les animations dont une interface n'a pas besoin et les retirer.
- **review-animations** — relire le code d'animation avec une barre de qualité élevée. Par défaut, signale les problèmes ; l'approbation est l'exception.
- **write-swift** — écrire du Swift moderne (types valeur, sécurité des données Swift 6, concurrence).

## Aide-mémoire

- `ui-cheatsheet.md` et `performance-cheatsheet.md` à la racine.
- `references-README.md` : le README du dépôt.

## Pour l'utilisateur ([nom])

Très utile pour ses sites (concours d'éloquence, Noël Solidarité) : `mobile-native` pour que le site ait l'air d'une appli sur téléphone, `fix-layout-shift` pour les sauts de mise en page, `learn-taste` pour consigner ses corrections de design en règles (le livre qui défile, les animations tactiles), et `review-animations` pour relire les animations avant de livrer.
