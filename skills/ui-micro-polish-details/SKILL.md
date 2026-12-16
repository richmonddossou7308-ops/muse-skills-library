---
name: ui-micro-polish-details
description: Micro-détails design-engineering qui rendent une interface finie — typographie, espacements, ombres, bordures, rayons concentriques, icônes, alignement optique, animations interruptibles, zones tactiles, performance — en revue quick/full avec avant/après. Use when UI feels off, flat, cramped, jumpy or unfinished, or for a final polish pass on [boulangerie]/ClientPlus/Richo/VendPlus surfaces.
---

# UI Micro-Polish Details

Adaptation originale inspirée de Make Interfaces Feel Better
(jakubkrehel/make-interfaces-feel-better, MIT, © 2026 Jakub Krehel) :
les petits détails composés font la finition. Exprimer chaque correction
dans le système de style déjà présent (CSS, Tailwind, CSS-in-JS) ; ne jamais
introduire un second système pour un polish.

## Typographie

- `text-wrap: balance` sur les titres, `pretty` sur le corps court ; éviter
  les orphelines, surtout en français où les mots sont longs.
- `font-variant-numeric: tabular-nums` pour prix F CFA, compteurs, totaux,
  timers : aucun saut de layout quand le chiffre change.
- `-webkit-font-smoothing: antialiased` à la racine si absent.
- Échelle et graisses franches ; texte tapé et autofill toujours lisibles ;
  tester le vrai texte français aux breakpoints, zéro débordement.

## Espacements et surfaces

- Rayons concentriques : rayon externe = rayon interne + padding. À grand
  padding, traiter les couches comme surfaces séparées.
- Alignement optique avant géométrique : triangles play, flèches, icônes
  asymétriques reçoivent un micro-décalage ; corriger le SVG si possible.
- Ombres en couches transparentes pour l'élévation ; bordures réservées à
  la structure et aux états (séparateurs, focus, sélection). Sur blanc/beige,
  ombre teintée chaude très légère, jamais de halo gris sale.
- Glass : bordure claire 1px, blur mesuré, contraste du texte vérifié sur le
  fond réel ; fallback opaque si backdrop-filter absent ou transparence réduite.
- Images : outline neutre 1px noir 10% (clair) / blanc 10% (sombre), jamais
  teinté marque ; coins et ratio constants dans une grille produit.
- Rythme : groupes serrés, sections respirées, espace au-dessus du titre
  supérieur à celui en dessous ; pas de padding uniforme partout.

## Icônes

- Épaisseur de trait accordée au texte : ~1,5px près du regular 400, ~2px
  près du semibold 600 ; une seule bibliothèque, un seul poids par surface.
- Un seul SVG `currentColor`, états par couleur/opacité CSS ; outline par
  défaut, fill réservé à l'état actif ; jamais d'assets séparés par état.
- Taille optique constante, alignement sur la ligne de base du texte voisin ;
  icônes directionnelles vérifiées en RTL si la surface le déclare.

## Animations et interactions

- Transitions CSS interruptibles pour les états interactifs ; keyframes
  réservés aux séquences uniques mises en scène.
- Entrées découpées et décalées ~100ms seulement si la séquence aide la
  hiérarchie ; jamais de stagger sur les interactions fréquentes.
- Sorties plus douces que les entrées : petit translateY fixe, ease-out.
- Press : `scale(0.96)`, jamais sous 0,95 ; désactivable si distrayant.
- Swap d'icône : opacity + scale 0,25→1 + blur 4px→0, sans toggle brutal.
- Retenue : pas d'animation custom sur hover/frappe répétés ; feedback
  instantané ou ≤150ms ; le mouvement n'est jamais le seul signal d'état.
- `prefers-reduced-motion` : alternative intentionnelle qui garde le
  changement d'état lisible, pas un kill global qui détruit le feedback.
- Relire le mouvement au ralenti (10%) et parcourir hover, focus, active,
  loading, empty avant de déclarer fluide.

## Performance et fluidité

- Jamais `transition: all` ni `will-change: all` : propriétés exactes,
  will-change seulement transform/opacity/filter si saccade au premier frame.
- Pas d'animation de propriétés de layout en boucle ; blur et ombres bornés,
  surtout sur Android bas de gamme et longues listes produits.
- Médias lazy, dimensions réservées (zéro CLS), vidéos jamais toutes lancées.
- Zones tactiles ≥44×44px (mobile), ≥40px desktop dense ; étendre par
  pseudo-élément sans chevaucher la cible voisine.

## Revue : quick et full

- `quick` : parcours principal, constats HIGH/MEDIUM seulement, plafond 5.
- `full` (défaut) : typographie, surfaces, animations, icônes, performance,
  plafond 15. Déclarer périmètre, framework et limites d'inspection.
- Chaque constat : sévérité, lieu fichier:ligne ou écran/composant,
  avant/après actionnable, principe violé et impact utilisateur.
- Consolider un défaut systémique en une ligne listant tous les lieux.
- Inclure 2-5 candidats « considérés mais rejetés » réels, sans remplissage.
- Verdict : Block si un HIGH reste, Needs changes si MEDIUM/LOW, Approve
  seulement sans constat actionnable ; lister les vérifications non faites.
