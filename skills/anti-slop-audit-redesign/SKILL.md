---
name: anti-slop-audit-redesign
description: Audit anti-slop et redesign ciblé d'une interface existante (critique scorée, audit technique P0-P3, bolder/quieter/distill/typeset/layout/polish/harden) adapté aux sites blanc/beige/glass de [nom] ([boulangerie], ClientPlus, Richo, VendPlus) avec zéro overflow et fluidité mesurée. Use when a page looks generic AI-made, needs critique/audit before shipping, or a section must be redesigned without losing product truth.
---

# Anti-Slop Audit & Redesign

Adaptation originale inspirée d'Impeccable (pbakaus/impeccable, Apache-2.0) :
vocabulaire de pilotage + critique + audit + détecteur de slop. Aucun script,
installateur, binaire ou mode live n'est exécuté par cette skill ; les
constats viennent de l'inspection du rendu et du code fournis.

## Principe directeur

Le slop n'est pas une couleur ou un effet isolé : c'est un choix par réflexe,
interchangeable d'un produit à l'autre. Un gradient, une carte ou du glass
peuvent être justes s'ils servent le produit. Le brief explicite gagne
toujours : palette, police ou époque épinglées par l'utilisateur ne sont
jamais « corrigées » vers le goût de l'agent.

## Signaux à traquer (cumul, pas isolation)

- Gradient violet-bleu par défaut, texte en gradient, glow décoratif.
- Cartes répétitives même taille icône+titre+texte comme structure de page ;
  cartes imbriquées dans des cartes ; tuile d'icône arrondie au-dessus de
  chaque titre.
- Police unique par défaut sans hiérarchie (tout en même graisse/taille),
  titres centrés partout, eyebrow/kicker au-dessus de chaque section.
- Texte gris délavé sur fond coloré ; contraste corps < 4,5:1, grand texte
  < 3:1 ; secondaire non teinté depuis la teinte de surface.
- Padding écrasé ou uniforme sans rythme : groupes serrés, séparation
  généreuse, plus d'espace au-dessus d'un titre qu'en dessous.
- Hiérarchie de titres sautée, texte minuscule, cibles tactiles < 44px.
- Overflow horizontal, texte tronqué ou qui déborde de son panneau,
  formulaires illisibles (texte tapé/autofill invisible), panneau sans
  retour arrière visible.
- Animation décorative sur interactions fréquentes, `transition: all`,
  blur/shadow illimités qui font chuter les fps au scroll.
- Contenu interchangeable : la section pourrait partir dans un autre
  produit sans changer un mot ; chiffres ou témoignages inventés.

## Contexte [nom] (contraintes dures)

- Identité blanc / beige clair / glassmorphism givré quand demandé ; le
  glass reste lisible : fond réel derrière, contraste vérifié, fallback
  `prefers-reduced-transparency` et sans backdrop-filter.
- Zéro overflow mesuré à 320, 360, 390, 768, 1024, 1440 px ; aucun scroll
  horizontal ; descriptions complètes, jamais tronquées en silence.
- Fluidité : médias lazy, pas toutes les vidéos démarrées ensemble,
  animations transform/opacity, scroll mesuré avant/après si on l'optimise.
- Vérité produit intacte : prix, contacts, catalogue et textes dictés ne
  changent pas pendant un redesign ; demander avant de remplacer un fait.
- [boulangerie] : nom affiché « [boulangerie] » seul, prix en F CFA, premier écran
  qui vend, WhatsApp visible tôt. Richo : aucun nom de fournisseur ni jargon
  technique visible. ClientPlus/VendPlus : aucune promesse de revenu.

## Workflow audit (ne rien corriger pendant l'audit)

1. Résoudre la cible : page, section ou composant nommé ; un périmètre
   étroit relu de près bat une page entière survolée.
2. Inspecter le rendu réel aux tailles de livraison (captures mobile +
   desktop) avant le code ; noter ce qui n'a pas été inspecté.
3. Critique design : spécificité produit, hiérarchie, charge cognitive,
   parcours de l'action principale, états vide/erreur/chargement.
4. Audit technique, 5 dimensions notées 0-4 : accessibilité, performance,
   theming/tokens, responsive, anti-slop. Constats classés P0 (bloquant)
   à P3 (polish), chacun avec preuve (capture, fichier:ligne, mesure).
5. Séparer constats déterministes (contraste, overflow, cible tactile) du
   jugement visuel ; signaler les faux positifs possibles.
6. Livrer la liste priorisée et demander quelle tranche appliquer, sauf si
   l'utilisateur a déjà ordonné la correction.

## Workflow redesign (une tranche à la fois)

Choisir le verbe juste plutôt que « rends ça beau » :

- `bolder` amplifier un design trop sage ; `quieter` calmer un design bruyant.
- `distill` retirer ce que la page n'a pas besoin de dire.
- `typeset` réparer police, échelle, graisse, mesure 65-75ch, titres équilibrés.
- `layout` réparer espacements, rythme, alignements, grille.
- `colorize` apporter la couleur du produit à une interface grise.
- `animate` ajouter feedback et transitions interruptibles, avec retenue.
- `polish` passe finale avant livraison ; `harden` erreurs, i18n, overflow,
  cas limites ; `clarify` réécrire le texte flou sans changer les faits.
- `adapt` tailles d'écran et tactile ; `optimize` chargement et rendu.

Raffinement = préserver identité, comportement et texte hors périmètre.
Refonte = garder vérité produit et contraintes, traiter l'ancien look comme
anti-référence. Après chaque tranche : re-capturer, mesurer overflow et
fluidité, vérifier les états, puis seulement déclarer terminé.

## Sortie attendue

- Verdict clair, constats P0-P3 avec preuve et correction proposée.
- Avant/après mesurés (overflow px, contraste, fps ou poids média) quand
  la tranche prétend améliorer ces points.
- Réserves honnêtes : non inspecté, non mesuré, verdict téléphone en attente.
- Jamais « vérifié » sur la seule foi du code : le rendu décide.
