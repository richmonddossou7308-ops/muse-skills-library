# Aperçu AR WebXR fallback produit

## Use when / Not for
Proposer WebXR AR ou model-viewer pour placer un meuble/produit, avec fallback 3D/photo selon appareil. Use when customers check size at home. Not for promising AR on every phone.

## Contexte utilisateur
- Sites premium fluides, mobile d'abord, public souvent Android bas de gamme et réseau variable au Bénin.
- Vidéo associée en 720p, aucun filigrane, aucun prix/contact/date inventé.
- Machine locale: aucun GPU, Blender Cycles CPU lent, Three.js 0.187.0 et GSAP 3.15.1 installés dans `~/workspace/tools/design-motion/js/`, ModernGL 5.13.0 disponible.
- Focus de cette skill: échelle réelle, placement sol, décision achat.

## Architecture de scène
Détection support, bouton AR conditionnel, modèle glTF échelle mètres, USDZ iOS si pipeline disponible, viewer 3D sinon, dimensions HTML toujours visibles.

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
1. Vérifier échelle.
2. origine au sol.
3. tester Android compatible.
4. préparer fallback.
5. instructions placement courtes.
6. prix/commande hors AR.
7. mesurer abandon..

## Pièges
- Promettre AR iPhone via WebXR seul.
- modèle échelle fausse.
- bouton mort.
- aucun fallback.
- textures lourdes..
- Ne jamais cacher un filigrane, payer, créer un compte ou promettre un support navigateur sans accord et preuve.
- Ne jamais laisser le canvas couvrir écriture, prix ou bouton; vérifier 360 px de large.
- Ne jamais tester seulement en émulateur desktop: au moins un Android réel ou dégradation automatique prudente.

## Fallbacks obligatoires
- `prefers-reduced-motion`: poster ou stations statiques, aucune rotation automatique.
- WebGL absent ou contexte perdu: poster, galerie, prix et CTA HTML fonctionnels.
- Réseau lent: poster d'abord, 3D différée, bouton explicite si modèle lourd.
- FPS bas: baisser DPR, couper post-processing, ombres, particules, puis LOD.

## Critères testables
- [ ] Bouton seulement si supporté.
- [ ] dimensions exactes affichées.
- [ ] fallback en 1 tap.
- [ ] modèle AR <=3 Mo visé.
- [ ] aucun écran noir..
- [ ] Aucun débordement horizontal à 360x740, 720x1280 et desktop.
- [ ] Poster visible avant 3D, CTA utilisable sans attendre le modèle.
- [ ] FPS, poids transféré, draw calls et triangles notés dans le rapport de livraison.
- [ ] Capture finale sans filigrane, texte lisible, produit entier dans le cadre.

## Prérequis et prix honnêtes
WebXR navigateur variable, aucun compte; USDZ peut exiger outil Apple/compte selon pipeline, signaler avant promesse.
- Aucun paiement ni compte ne doit être engagé par cette skill sans accord explicite de l'utilisateur.
- Une skill enseigne la méthode; elle ne remplace ni modèle 3D client, ni appareil de test, ni service payant éventuel.
