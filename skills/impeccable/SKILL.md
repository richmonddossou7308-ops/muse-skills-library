# Impeccable — Le vocabulaire de design pour ton agent de code

Source : pbakaus/impeccable sur GitHub, licence Apache 2.0. « The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. » Le dépôt entier est énorme (près de 1 Go : CLI Rust, extensions, démos…) — seule la skill est copiée ici (`skill/`).

Utilise cette skill quand l'utilisateur veut concevoir, refaire, critiquer, auditer, polir, simplifier, durcir ou animer une interface : sites web, pages d'atterrissage, tableaux de bord, UI produit, composants, formulaires, paramètres, onboarding, états vides, écrans iOS ou Android natifs. Elle couvre la revue UX, la hiérarchie, la mise en page, la typographie, la couleur, le mouvement, le texte UX, l'accessibilité, le responsive, les cas limites, et la capture ou documentation de systèmes de design (DESIGN.md, tokens). Pas pour les tâches backend ou non-UI.

## Le texte complet

Le texte intégral de la skill est dans `SKILL.src.md` (fichier source, avec des emplacements comme `{{scripts_path}}` à remplacer par le chemin de ce dossier). Lis-le avant de concevoir ou de critiquer une interface.

## Principes de base

- Terminer le travail : aucun raccourci, le livrable est complet, sauf les assets que l'utilisateur doit fournir.
- Adapter l'ambition au mode de la surface. Persuader et Expérience : engagement total, travail audacieux avec un point de vue. Opérer et Lire : précision et retenue.
- Vérifier en regardant le résultat rendu aux tailles où il sera livré (web : `impeccable shot <page>` via le CLI), et grouper les vérifications : corriger ce qu'un regard montre avant de regarder à nouveau.
- **Le brief gagne.** Respecter l'esthétique, l'époque, les matériaux, les polices et les palettes épinglés, même quand ils contredisent un avertissement de motif saturé. Rediriger un brief clair vers ton goût est un échec.
- **Le raffinement préserve ; la refonte remplace.** Le raffinement garde l'identité, le comportement, le texte et tout ce qui est hors périmètre. Demander avant de remplacer le texte factuel ou d'ajouter des affirmations. La refonte garde la vérité du produit, le contenu, la fonction et les contraintes, mais traite l'ancien look comme une preuve et une anti-référence.

## Contenu du dossier

- `SKILL.src.md` — le texte complet de la skill.
- `agents/` — 5 agents spécialisés : producteur d'assets, documenteur, relecteur final, applicateur d'éditions manuelles, relecteur de mouvement.
- `reference/` — la documentation de référence (dont DESIGN.md).
- `scripts/` — le CLI `impeccable` et ses scripts de navigateur (captures, session DOM). Le CLI se lance par `npx impeccable` ou via `scripts/impeccable`. Ne rien installer ni lancer sans l'accord explicite de l'utilisateur.
- `hermes-plugin/` — plugin Hermes.

## Pour l'utilisateur ([nom])

Complète les skills de design déjà installées (awesome-design-md, les 22 skills d'Emil Kowalski) : `impeccable` sert à critiquer et auditer une interface avant de la livrer — attraper le « slop IA » (le look générique d'IA) avant qu'il parte en ligne — et à documenter le système de design (DESIGN.md) de ses sites. Voir aussi la skill `taste-skill`, qui poursuit le même but avec une autre méthode.
