---
name: refraction-verre-cross-browser-webgl
description: "Use when: implémenter une vraie réfraction de verre liquide sur le web compatible Safari/Firefox/Chrome (WebGPU/WebGL2 + fallback), ou décider si l'effet vaut son coût sur mobile. Not for: simple verre dépoli CSS (catalogue-verres-glassmorphism-choix-usage) ou Liquid Glass natif iOS."
---

# Réfraction verre cross-browser — technique et décision

## Le problème
La réfraction par filtre SVG (displacement map) ne fonctionne pleinement que sous Chromium ; Safari/Firefox retombent sur un simple flou. Pour un vrai effet verre liquide identique partout, il faut rendre la réfraction en WebGL2/WebGPU : capturer ou redessiner le fond, appliquer déplacement + dispersion chromatique légère + reflet spéculaire dans un shader, avec fallback CSS dépoli.

## Échelle de fallback obligatoire
1. WebGPU si disponible et fps mesuré suffisant.
2. Sinon WebGL2, résolution réduite (0.5-0.75×), lentille limitée.
3. Sinon verre dépoli CSS blanc (recette catalogue-verres-glassmorphism-choix-usage).
4. `prefers-reduced-transparency` ou reduced-motion : surface quasi pleine, aucun effet.
Le contenu, les prix et les CTA ne dépendent jamais de l'étage atteint.

## Coûts réels à annoncer avant de promettre
- Snapshot/redessin du fond : mémoire GPU, images cross-origin bloquées par CORS, contenu dynamique (vidéo, canvas) difficile à capturer fidèlement.
- Lentille >50% du viewport : instabilités Safari connues, chauffe et batterie sur mobile bas de gamme.
- Chaque frame de réfraction = shader plein élément ; pause hors écran et quand l'onglet est caché, boucle arrêtée au repos.
- Budget : un seul élément réfractant signature par page ; jamais une grille de cartes réfractantes.

## Règles [nom]
- Verre blanc dépoli par défaut ; la réfraction est un accent waouh, pas la surface de vente.
- Aucun contour doré, aucun bord lumineux/rim blanc, même en mode liquide.
- CTA WhatsApp/achat, prix, formulaires : hors lentille, jamais déformés.
- Mesurer fps et fluidité sur téléphone réel Android bas de gamme ; sous le seuil, fallback dépoli automatique.
- Bibliothèques tierces de réfraction : vérifier licence du fichier LICENSE mot pour mot (un README « MIT » avec NOASSERTION GitHub ne suffit pas), ne jamais embarquer un build minifié non audité, préférer réimplémenter le shader minimal.

## Décision
Site de vente mobile Bénin → dépoli CSS, réfraction refusée sauf demande explicite mesurée. Vitrine premium desktop → réfraction WebGL2 avec fallback. Démo/waouh assumé → WebGPU + WebGL2 + dépoli, budgets annoncés.

## Paramètres shader de départ
- Déplacement maximal : 6-14px au bord, nul au centre de la lentille.
- Dispersion chromatique : décalage RGB 1-2px, jamais plus.
- Flou de fond intégré : échantillons limités, rayon proportionnel à la taille.
- Reflet spéculaire : lobe doux suivant le pointeur, intensité faible, pas de rim lumineux permanent.
- Teinte : blanc neutre ; toute teinte colorée doit venir de la marque, pas de l'effet.
- Bord de lentille : transition douce 8-16px pour éviter l'aliasing.

## Cycle de vie
1. Détection capacité : WebGPU, sinon WebGL2, sinon dépoli CSS.
2. Premier rendu après le contenu utile, jamais avant le premier écran vendeur.
3. Pause : hors écran, onglet caché, batterie faible si signalée, fps sous seuil.
4. Reprise sans saut visuel ; perte de contexte WebGL = fallback dépoli immédiat.
5. Redimensionnement : recalcul borné, pas de réallocation à chaque pixel.
6. Nettoyage : libération textures/programmes à la navigation SPA.

## Tests
1. Chrome, Safari, Firefox : même intention visuelle, fallback propre.
2. Téléphone Android bas de gamme : fps, chauffe, scroll.
3. Images cross-origin et vidéo de fond : comportement connu et documenté.
4. Reduced-transparency/motion : surface pleine lisible.
5. CTA et prix hors lentille, jamais déformés.

## Alternatives moins coûteuses au même effet perçu
- Dépoli CSS + reflet diagonal statique : 90% de l'impression, 5% du coût.
- Lentille SVG Chromium-only avec fallback dépoli assumé ailleurs.
- Image de fond pré-floutée servie en WebP, verre semi-transparent par-dessus.
- Réfraction limitée au survol desktop, dépoli au tactile.
- Vidéo courte bouclée d'un vrai verre pour un hero, poster statique mobile.

## Signaux d'arrêt
- Fps mesuré sous le seuil sur téléphone réel après réduction de résolution.
- Fond dynamique impossible à capturer fidèlement (vidéo, cartes, canvas tiers).
- Le client ne distingue pas l'effet du dépoli sur son téléphone.
- Le budget JS/GPU menace le premier écran vendeur.
