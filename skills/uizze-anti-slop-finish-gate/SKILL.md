---
name: uizze-anti-slop-finish-gate
description: Measurable anti-UI-slop finish gate adapted from Uizze/Anti UI Slop - design contract, counted checks (accent, radius scale, inert controls, missing states), separate-context critique in at most three rounds, rendered desktop+phone proof. Use before shipping or redesigning a [boulangerie], ClientPlus, Richo or VendPlus screen, or when the user says anti-slop, Uizze, finish gate, or that a UI looks generic/AI-made. Free workflow only, no Uizze account or paid MCP.
---

# Anti-slop : contrat + porte de finition comptée (adapté d'Uizze)

Skill originale adaptée du workflow public Uizze / Anti UI Slop
(https://uizze.com , https://github.com/uizze/uizze , vérifié 2026-12-15,
commit 63e3b09). Licences du dépôt : code/texte Uizze en MIT ; les skills
`anti-ui-slop` et `ui-design` en Apache-2.0 avec notices tierces
(MANIFEST/NOTICE, playbooks dérivés d'Impeccable) ; `ui-radar`,
`image-to-ui`, `uizze-ui` en MIT. Le MCP Uizze et sa bibliothèque
d'écrans de référence sont un service payant (compte + token) : cette
skill n'en a pas besoin et ne doit jamais prétendre y être connectée.
Ne pas recopier les playbooks Apache-2.0 sans leurs LICENSE/NOTICE.

Complémentaire, pas doublon : `audit-ai-design-slop` diagnostique,
`no-ai-design-slop` garde pendant la construction, `frontend-design-direction`
couvre la recherche de références UIZZE optionnelle. Ici : la porte de
sortie mesurable avant de déclarer un écran fini.

## 1. Contrat (avant de coder ou de juger)

Écrire en quelques lignes, dans le fil ou un fichier du projet :

- Public, tâche principale, action principale de l'écran.
- La page par défaut de cette catégorie (le réflexe générique) ET son
  opposé prévisible — choisir l'opposé reste un réflexe. Nommer ce que
  CE produit montre que ni l'un ni l'autre ne montre.
  Ex. [boulangerie] : pas une landing pâtisserie générique ni son inverse
  brutaliste, mais le catalogue réel qui vend dès le premier écran,
  prix F CFA et WhatsApp visibles.
- Direction visuelle en une phrase + tokens existants réutilisés
  (composants, couleurs, rayons du projet d'abord ; ne pas inventer un
  second système pour une extension).
- Preuve du produit dès la vue par défaut, sans clic. Jamais de clients,
  témoignages, statistiques ou capacités inventés.

## 2. États réels

Pour chaque vue de données : loading, vide, erreur, succès — construits,
pas promis. Actions destructives discrètes jusqu'au moment utile.
Valeurs longues (email, nom de boutique, montant) lisibles sur téléphone.
Texte tapé et autofill lisibles ; chaque panneau a un retour clair
(règle [nom], née d'un défaut réel).

## 3. Comptage de finition (chiffres, pas impressions)

Compter dans le rendu et le code modifié ; tout écart = correction, pas
jugement de goût :

- 1 seule teinte d'accent (hors couleurs sémantiques d'état assumées).
- Tous les rayons de coin issus d'une échelle déclarée (ex. 8/12/16/24).
- 0 emoji dans le chrome UI ; 0 dégradé sans raison de marque écrite.
- 0 libellé dupliqué pour une même intention ; 0 contrôle inerte
  (chaque bouton/lien fait quelque chose de réel ou disparaît).
- 0 couleur ou rayon brut hors tokens dans les fichiers modifiés.
- Chaque vue de données : loading + vide + erreur présents (compter).
- Zéro débordement horizontal mesuré à 320 / 360 / 390 / 768 / 1440 px.
- Contraste texte/fond et focus clavier vérifiés sur le rendu.

Un script de comptage tiers (ex. `count-finish.mjs` d'Uizze, ou leur
GitHub Action « UI Slop Gate ») ne s'exécute qu'après lecture de son code
et accord ; le comptage manuel/grep ci-dessus suffit par défaut.

## 4. Critique en contexte séparé, 3 rounds maximum

- Rendre l'écran réel : desktop + téléphone (390 px ; un navigateur
  headless ne descend pas toujours sous ~500 px en fenêtre — utiliser un
  iframe 390 px ou un vrai viewport mobile).
- Un critique qui n'a pas écrit le code (sous-agent frais ou second
  modèle) reçoit : le contrat, les captures, et si disponible une
  référence réelle comparable. Il nomme LA différence la plus impactante.
- Corriger cette seule chose, re-rendre, recommencer — maximum 3 rounds.
  Garder le meilleur candidat, pas forcément le dernier.
- Ne jamais noter son propre rendu : l'auteur ancre sur ce qu'il a fait.
- Références réelles : s'en inspirer pour la structure et les états,
  ne jamais copier l'écran, la marque ou les assets d'un autre produit.
  Sans accès payant Uizze, utiliser les références fournies par [nom]
  ou des captures publiques licites, et le dire.

## 5. Preuve et remise

- Joindre les captures desktop + mobile des états testés ; distinguer
  explicitement « vérifié au rendu » de « vérifié au code seulement ».
- Lister les checks bloqués ou sautés (pas d'outil image, pas de rendu
  mobile…) au lieu de déclarer un passage complet.
- Le verdict final sur téléphone réel de [nom] reste le vrai test
  pour [boulangerie]/Concours ; ne pas présenter la porte comme sa validation.
- Cette porte n'autorise ni publication, ni achat, ni nouvelle
  dépendance, ni compte : elle juge et corrige l'écran demandé.

## Application rapide par projet

- [boulangerie] : premier écran qui vend, catalogue 8 produits réel,
  « [boulangerie] » seul (jamais le nom personnel), Calavi & Lokossa
  (Agnivèdji), fluidité et zéro overflow avant tout effet.
- Richo : blanc + beige clair, glassmorphism givré, logo vivant,
  aucun jargon fournisseur visible, seul le résultat devant.
- ClientPlus : machine à clients pour boutiques francophones, actions
  WhatsApp réelles, aucun bouton promesse sans fonction derrière.
- Dashboard VendPlus : blanc, peu de couleurs/textes, uniquement des
  chiffres réels et fiables — un chiffre absent vaut mieux qu'inventé.
