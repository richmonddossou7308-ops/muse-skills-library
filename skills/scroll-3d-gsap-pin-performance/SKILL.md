# Scroll 3D GSAP pin performance

## Use when / Not for
Épingler une scène 3D pendant un récit scroll GSAP sans jank, sauts mobile ni texte débordant. Use when a pinned canvas tells a product story. Not for simple reveal animations.

## Contexte utilisateur
- Sites premium fluides, mobile d'abord, public souvent Android bas de gamme et réseau variable au Bénin.
- Vidéo associée en 720p, aucun filigrane, aucun prix/contact/date inventé.
- Machine locale: aucun GPU, Blender Cycles CPU lent, Three.js 0.187.0 et GSAP 3.15.1 installés dans `~/workspace/tools/design-motion/js/`, ModernGL 5.13.0 disponible.
- Focus de cette skill: pin court, étapes produit, sortie propre vers section suivante.

## Architecture de scène
GSAP ScrollTrigger installé, canvas sticky CSS souvent préférable au pin JS, progression scrub amortie, sections hauteur contrôlée, refresh après fonts/images.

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
1. Choisir sticky ou pin.
2. 3-5 étapes.
3. scrub 0.5-1.
4. anticipatePin mesuré.
5. tester barre URL mobile.
6. ancres.
7. reduced-motion sans pin long..

## Pièges
- Pin 400vh ennuyeux.
- refresh tardif sauts.
- texte sur modèle.
- scroll tactile bloqué.
- animations concurrentes..
- Ne jamais cacher un filigrane, payer, créer un compte ou promettre un support navigateur sans accord et preuve.
- Ne jamais laisser le canvas couvrir écriture, prix ou bouton; vérifier 360 px de large.
- Ne jamais tester seulement en émulateur desktop: au moins un Android réel ou dégradation automatique prudente.

## Fallbacks obligatoires
- `prefers-reduced-motion`: poster ou stations statiques, aucune rotation automatique.
- WebGL absent ou contexte perdu: poster, galerie, prix et CTA HTML fonctionnels.
- Réseau lent: poster d'abord, 3D différée, bouton explicite si modèle lourd.
- FPS bas: baisser DPR, couper post-processing, ombres, particules, puis LOD.

## Critères testables
- [ ] Aucun saut >4 px aux bornes visé.
- [ ] FPS >=45 mobile.
- [ ] sortie pin nette.
- [ ] texte jamais couvert.
- [ ] retour haut exact..
- [ ] Aucun débordement horizontal à 360x740, 720x1280 et desktop.
- [ ] Poster visible avant 3D, CTA utilisable sans attendre le modèle.
- [ ] FPS, poids transféré, draw calls et triangles notés dans le rapport de livraison.
- [ ] Capture finale sans filigrane, texte lisible, produit entier dans le cadre.

## Prérequis et prix honnêtes
GSAP licence standard no-charge installé; Three.js MIT; aucun compte.
- Aucun paiement ni compte ne doit être engagé par cette skill sans accord explicite de l'utilisateur.
- Une skill enseigne la méthode; elle ne remplace ni modèle 3D client, ni appareil de test, ni service payant éventuel.
