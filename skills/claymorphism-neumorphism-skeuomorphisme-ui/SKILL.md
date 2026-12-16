---
name: claymorphism-neumorphism-skeuomorphisme-ui
description: "Use when: concevoir une interface claymorphism (surfaces gonflées mates), neumorphism (ombres doubles extrudées) ou skeuomorphisme moderne, ou choisir entre ces styles et le glassmorphism. Not for: claymation vidéo personnages pâte à modeler, ou le verre dépoli (catalogue-verres-glassmorphism-choix-usage)."
---

# Claymorphism, neumorphism, skeuomorphisme moderne

## Les trois styles, sans confusion
- **Claymorphism** : surfaces opaques mates, très arrondies (radius ≥20px), gonflées comme de l'argile, ombre externe douce + reflets internes haut/bas. Ludique, tactile, enfantin premium. Idéal : éducation, concours jeunesse, app familiale, boutons d'action joyeux.
- **Neumorphism** : élément de même couleur que le fond, extrudé par double ombre (claire en haut-gauche, sombre en bas-droite). Élégant mais contraste faible par construction. Idéal : réglages, lecteur audio, tableau de bord calme. Dangereux pour vente : boutons peu visibles.
- **Skeuomorphisme moderne** : matière réelle suggérée (cuir, métal, verre, papier) avec sobriété actuelle, pas le kitsch 2010. Idéal : produit artisanal, horlogerie, instrument, objet dont la matière est l'argument.

## Recettes de base
Clay :
```css
.clay{
  background:#fdf6ec; border-radius:28px;
  box-shadow: 12px 12px 24px rgba(120,90,40,.18),
    inset -6px -6px 12px rgba(120,90,40,.12),
    inset 6px 6px 12px rgba(255,255,255,.9);
  transition: transform .35s cubic-bezier(.34,1.56,.64,1); /* rebond doux */
}
.clay:active{ transform: scale(.97); }
```
Neumorphique (fond et élément même teinte, ex. #eef1f6) :
```css
.neu{ background:#eef1f6; border-radius:20px;
  box-shadow: 8px 8px 16px #c9d0dd, -8px -8px 16px #ffffff; }
.neu-enfonce{ box-shadow: inset 6px 6px 12px #c9d0dd, inset -6px -6px 12px #ffffff; }
```

## Garde-fous [nom]
- Contraste : le neumorphism échoue souvent le 4.5:1. Texte et icônes d'action toujours en encre sombre pleine ; jamais un CTA d'achat/WhatsApp en pur neumorphique, il doit se voir en 1 seconde.
- Un style par page. Clay + glass + neu mélangés = catalogue de démonstration, pas un produit.
- Ombres multiples = coût de peinture. Limiter le nombre d'éléments clay/neu animés simultanément sur mobile bas de gamme ; animer transform/opacity, jamais box-shadow en boucle.
- `prefers-reduced-motion` : rebond clay supprimé, état final immédiat.
- Cibles ≥44px, zéro débordement 320-1440px, français budgété dans les cartes gonflées (le padding clay mange la place).
- Pas de dégradé violet par défaut ; palette chaude blanc/beige compatible avec les sites [nom], un accent.

## Choisir
Public jeune/familial, ton joyeux → clay. Interface calme, réglages, audio → neu avec encre forte. Matière produit comme argument → skeuomorphisme sobre. Vente directe → glass dépoli ou surface pleine, ces trois styles en accent seulement.

## Variantes et composants
- Bouton clay : gonflé au repos, enfoncé à l'appui, libellé encre sombre gras.
- Carte clay produit : photo réelle dans cadre arrondi, prix sur plaque pleine, pas sur l'argile teintée.
- Interrupteur neumorphique : rail enfoncé, pastille extrudée, état actif par couleur d'accent + libellé, jamais par l'ombre seule.
- Jauge/progression neu : remplissage accent visible, pourcentage en texte.
- Skeuomorphisme sobre : une seule matière suggérée par écran, texture légère, pas de vis ni de couture décorative gratuite.
- Icônes : formes pleines arrondies pour clay, ligne fine pour neu, jamais mélangées.

## Accessibilité et tests
1. État actif/inactif lisible sans percevoir l'ombre.
2. Focus clavier visible : anneau accent 2px, l'ombre ne suffit pas.
3. Contraste texte ≥4.5:1 mesuré, surtout neumorphique.
4. Captures 320-1440px, padding clay compté dans la largeur.
5. Reduced-motion : aucun rebond, aucun enfoncement animé.
6. Fluidité mesurée avec toutes les ombres visibles au scroll.

## Palette et typographie
- Clay : fonds crème/blanc cassé, accents bonbon mais désaturés, typo ronde ou humaniste grasse pour titres.
- Neu : monochrome froid ou chaud, un seul accent, typo neutre lisible en petit.
- Skeuo : couleurs de la matière réelle, typo éditoriale sobre.
- Jamais de texte fin clair sur surface gonflée ou extrudée.
- Prix et chiffres : encre pleine, alignement stable, aucune ombre portée sur les chiffres.

## Quand refuser ces styles
- Page de paiement, formulaire critique, tableau dense : surface pleine.
- Marque luxueuse sombre : clay casse le ton.
- Public pressé sur mobile lent : ombres multiples réduites au minimum.
