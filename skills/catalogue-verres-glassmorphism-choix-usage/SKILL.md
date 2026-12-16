---
name: catalogue-verres-glassmorphism-choix-usage
description: "Use when: choisir entre les types de verre UI (dépoli frosted, crystal, prism, smoke, holographic, iridescent, thin, liquid) pour un site ou une app, ou appliquer la recette glassmorphism blanc dépoli de [nom]. Not for: implémenter la réfraction WebGL cross-browser (refraction-verre-cross-browser-webgl), le Liquid Glass natif iOS (liquid-glass-design), ou les capsules SDF qui fusionnent (sdf-glass-micro-interactions-lisibles)."
---

# Catalogue des verres — choisir le bon glassmorphism par usage

## Règle [nom], non négociable sur ses sites
Verre **blanc, vraiment dépoli**, très joli, texte sombre lisible dessus.
- AUCUN contour doré, AUCUN bord lumineux, AUCUN rim blanc brillant.
- Contraste texte ≥ 4.5:1 mesuré sur le fond réel, pas sur un fond imaginaire.
- Le verre décore, il ne porte jamais seul une information : prix, CTA WhatsApp/achat et formulaires restent sur surface pleine ou quasi pleine, jamais morphés, jamais retardés.
- Un seul type de verre signature par page. Mélanger crystal + holographic + smoke = soupe.

## Les types et quand les utiliser
1. **Frosted dépoli (défaut [nom])** — `backdrop-filter: blur(14-20px) saturate(1.2)`, fond blanc 55-72% d'opacité, bordure 1px blanc 35% mate (pas lumineuse), ombre douce diffuse. Cartes, barres, panneaux, fiches produit. Lisible partout, coût GPU modéré si surface limitée.
2. **Thin / ultra-léger** — blur 8px, blanc 35%. Voiles sur photo hero, étiquettes. Jamais sous du petit texte.
3. **Crystal / verre taillé** — facettes, réfraction par bruit SVG ou gradient angulaire, arêtes nettes. Bijou, parfum, produit premium en hero. Coûteux et vite illisible : réservé à un élément décoratif, pas à une carte de prix.
4. **Prism / dispersion** — frange chromatique légère aux bords (décalage RGB de 1-2px). Accent ponctuel : logo, badge, bord de carte vedette. Au-delà de 2px ça devient un bug d'affichage aux yeux du client.
5. **Smoke / fumé** — verre sombre translucide. Uniquement sur fond clair ou photo claire, texte blanc. Inverse de la règle [nom] : seulement si le client ou la marque l'exige, jamais par défaut.
6. **Holographic / iridescent** — reflet arc-en-ciel qui glisse selon l'angle ou le pointeur (conic-gradient + mix-blend). Carte collector, badge premium, fond de section festive. Jamais sous un prix ni un bouton d'achat : ça crie « faux » sur un site de vente.
7. **Aurora glass** — verre dépoli posé sur aurore/mesh gradient animé lentement. Hero de présentation, page d'accueil vitrine. L'aurore bouge, le verre reste calme.
8. **Liquid glass web** — réfraction réelle qui déforme le fond, goutte qui suit. Effet waouh maximal, coût maximal : voir refraction-verre-cross-browser-webgl pour la technique et ses fallbacks.

## Recette blanc dépoli [nom] (base)
```css
.verre-richmond{
  background: rgba(255,255,255,.62);
  -webkit-backdrop-filter: blur(18px) saturate(1.25);
  backdrop-filter: blur(18px) saturate(1.25);
  border: 1px solid rgba(255,255,255,.38); /* mate, jamais lumineuse, jamais dorée */
  border-radius: 20px;
  box-shadow: 0 12px 32px rgba(31,38,55,.14);
  color: #17202b;
}
@supports not (backdrop-filter: blur(1px)){
  .verre-richmond{ background: rgba(255,255,255,.92); } /* fallback plein, lisible */
}
@media (prefers-reduced-transparency: reduce){
  .verre-richmond{ background: rgba(255,255,255,.95); backdrop-filter:none; }
}
```

## Budgets et pièges
- `backdrop-filter` sur grande surface plein écran mobile bas de gamme = jank. Limiter la surface totale de verre flouté, préférer des cartes locales.
- Ne jamais empiler deux backdrop-filter l'un sur l'autre.
- Le flou ne doit jamais porter le contraste : tester sur la photo la plus claire et la plus sombre du catalogue réel.
- Zéro débordement 320-1440px, cibles ≥44px, contenu complet sans JS.
- Animation du verre : transform/opacity seulement ; animer le blur est interdit (repaint permanent).
- Vérifier sur téléphone réel : la fluidité mesurée décide, pas la capture desktop.

## Choix rapide
Vente/conversion → frosted dépoli. Vitrine premium → aurora glass ou crystal décoratif. Fête/collector → holographic en accent. Marque sombre imposée → smoke assumé. Waouh démo → liquid avec fallback.

## Variantes de finition
- Grain léger sur le verre : bruit SVG ou PNG répété à 3-5% d'opacité, jamais animé.
- Reflet diagonal unique : linear-gradient blanc 12% vers transparent sur le tiers supérieur, statique.
- Verre sur vidéo : blur plus faible (10px) pour garder le mouvement lisible, texte sur plaque pleine.
- Verre en mode sombre du site : blanc 14% sur fond sombre, texte blanc, contraste remesuré.
- Bordure intérieure mate : box-shadow inset 0 1px 0 rgba(255,255,255,.35) seulement si elle ne crée pas de rim lumineux visible.
- Coins : radius cohérent avec les cartes pleines du site, jamais un radius verre différent du système.

## Tests avant livraison
1. Captures 320, 390, 768, 1440px : zéro débordement, texte entier.
2. Contraste mesuré sur fond réel clair et sombre.
3. Scroll fps sur téléphone bas de gamme, verre visible.
4. Fallback sans backdrop-filter simulé : tout reste lisible.
5. Reduced-transparency et reduced-motion : états finaux propres.
6. CTA et prix hors verre ou sur plaque pleine, tappables.
