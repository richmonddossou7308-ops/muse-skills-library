# Hero 3D immersif mobile Bénin

## Use when / Not for
Concevoir un hero Three.js premium fluide sur Android bas de gamme et réseau mobile au Bénin, poster 2D immédiat, chargement différé et budgets stricts. Use when a landing page needs a wow 3D hero. Not for games or heavy configurators.

## Contexte utilisateur
- Sites premium fluides, mobile d'abord, public souvent Android bas de gamme et réseau variable au Bénin.
- Vidéo associée en 720p, aucun filigrane, aucun prix/contact/date inventé.
- Machine locale: aucun GPU, Blender Cycles CPU lent, Three.js 0.187.0 et GSAP 3.15.1 installés dans `~/workspace/tools/design-motion/js/`, ModernGL 5.13.0 disponible.
- Focus de cette skill: hero commercial 720p-friendly, produit ou logo en rotation lente, texte HTML jamais dans le canvas.

## Architecture de scène
Couches: poster WebP, canvas plein fond, voile lisibilité, contenu HTML, CTA. Three.js 0.187 installé dans ~/workspace/tools/design-motion/js/node_modules, GSAP 3.15.1 pour entrées. Chargement: poster d'abord, import dynamique après LCP ou interaction, pause hors viewport.

Séparation stricte:
- HTML/CSS: texte, prix, CTA, navigation, états accessibles.
- Canvas: géométrie, lumière, caméra, effets.
- Données: catalogue et règles hors renderer.
- Poster 2D: affiché immédiatement et conservé comme fallback.

## Budgets performance chiffrés (cibles internes à mesurer)
- Hero mobile: 80k à 150k triangles visibles, 30 à 60 draw calls, DPR plafonné 1,5.
- Produit/configurateur: 150k triangles max visé, 60 draw calls max, textures actives 64 Mio max.
- Showroom/visite: chargement par zone, première zone 2,5 Mo max visé, 80 draw calls max.
- Frame 60 fps = 16,7 ms; viser médiane mobile 45 à 60 fps selon appareil, jamais promettre sans test réel.
- Textures: 1024 px mobile par défaut, 2048 px seulement surface héros; RGBA 1024 + mipmaps ≈ 5,33 Mio en mémoire GPU.
- Ombres: une lumière shadow max mobile, map 1024, ou ombre contact factice.
- Pause obligatoire hors viewport et onglet caché; reprise sans recréer toute la page.

Sources de méthode: documentation officielle Three.js (threejs.org/manual), Babylon.js optimisation https://doc.babylonjs.com/features/featuresDeepDive/scene/optimize_your_scene , SceneOptimizer https://doc.babylonjs.com/features/featuresDeepDive/scene/sceneOptimizer , MDN WebGL/WebGPU, page prix Spline https://spline.design/pricing quand Spline est concerné. Les budgets ci-dessus sont des cibles de production locales, pas des garanties éditeur.

## Étapes
1. Mesurer poster et poids.
2. prototyper une primitive.
3. importer glTF compressé.
4. limiter DPR.
5. brancher IntersectionObserver.
6. tester 360x740 et 720x1280.
7. livrer capture poster depuis la scène..

## Pièges
- Canvas qui bloque le scroll tactile.
- texte débordant sur mobile.
- DPR 3 qui tue le fill-rate.
- modèle 8 Mo sur 4G.
- ombres dynamiques partout..
- Ne jamais cacher un filigrane, payer, créer un compte ou promettre un support navigateur sans accord et preuve.
- Ne jamais laisser le canvas couvrir écriture, prix ou bouton; vérifier 360 px de large.
- Ne jamais tester seulement en émulateur desktop: au moins un Android réel ou dégradation automatique prudente.

## Fallbacks obligatoires
- `prefers-reduced-motion`: poster ou stations statiques, aucune rotation automatique.
- WebGL absent ou contexte perdu: poster, galerie, prix et CTA HTML fonctionnels.
- Réseau lent: poster d'abord, 3D différée, bouton explicite si modèle lourd.
- FPS bas: baisser DPR, couper post-processing, ombres, particules, puis LOD.

## Critères testables
- [ ] FPS médian >=50 sur Android entrée de gamme ou dégradation auto.
- [ ] LCP poster <2,5 s en 4G simulée.
- [ ] aucun débordement horizontal.
- [ ] CTA cliquable avant chargement 3D.
- [ ] poids 3D initial <=1,5 Mo gzip/br..
- [ ] Aucun débordement horizontal à 360x740, 720x1280 et desktop.
- [ ] Poster visible avant 3D, CTA utilisable sans attendre le modèle.
- [ ] FPS, poids transféré, draw calls et triangles notés dans le rapport de livraison.
- [ ] Capture finale sans filigrane, texte lisible, produit entier dans le cadre.

## Prérequis et prix honnêtes
Three.js MIT gratuit local; aucun compte; modèle client requis ou primitive originale; Blender 4.5.17 Cycles CPU lent pour poster seulement.
- Aucun paiement ni compte ne doit être engagé par cette skill sans accord explicite de l'utilisateur.
- Une skill enseigne la méthode; elle ne remplace ni modèle 3D client, ni appareil de test, ni service payant éventuel.
