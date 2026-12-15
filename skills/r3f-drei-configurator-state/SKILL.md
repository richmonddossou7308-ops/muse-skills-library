# Configurateur R3F drei état produit

## Use when / Not for
Structurer un configurateur React Three Fiber avec drei, état options, variantes matériaux, prix et partage de configuration. Use when React state drives product options. Not for vanilla sites or price logic alone.

## Contexte utilisateur
- Sites premium fluides, mobile d'abord, public souvent Android bas de gamme et réseau variable au Bénin.
- Vidéo associée en 720p, aucun filigrane, aucun prix/contact/date inventé.
- Machine locale: aucun GPU, Blender Cycles CPU lent, Three.js 0.187.0 et GSAP 3.15.1 installés dans `~/workspace/tools/design-motion/js/`, ModernGL 5.13.0 disponible.
- Focus de cette skill: choix couleur, matière, accessoire, résumé commande sans recharger modèle.

## Architecture de scène
Canvas R3F unique, composants produit mémoïsés, store léger type Zustand, useGLTF préchargé, Environment sobre ou éclairage manuel, Html limité aux étiquettes. Séparer données catalogue, règles compatibilité, rendu.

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
1. Modéliser options et incompatibilités.
2. nommer meshes stables.
3. précharger variantes.
4. appliquer matériaux partagés.
5. synchroniser URL.
6. tester changements rapides.
7. exporter résumé WhatsApp ou panier selon demande..

## Pièges
- Recréer Canvas à chaque option.
- setState dans useFrame.
- textures rechargées.
- prix calculé dans le composant 3D.
- drei Environment HDR externe lourd..
- Ne jamais cacher un filigrane, payer, créer un compte ou promettre un support navigateur sans accord et preuve.
- Ne jamais laisser le canvas couvrir écriture, prix ou bouton; vérifier 360 px de large.
- Ne jamais tester seulement en émulateur desktop: au moins un Android réel ou dégradation automatique prudente.

## Fallbacks obligatoires
- `prefers-reduced-motion`: poster ou stations statiques, aucune rotation automatique.
- WebGL absent ou contexte perdu: poster, galerie, prix et CTA HTML fonctionnels.
- Réseau lent: poster d'abord, 3D différée, bouton explicite si modèle lourd.
- FPS bas: baisser DPR, couper post-processing, ombres, particules, puis LOD.

## Critères testables
- [ ] Changement option <100 ms après préchargement.
- [ ] draw calls <=60.
- [ ] aucun flash blanc.
- [ ] configuration restaurée depuis URL.
- [ ] prix exact recalculé hors canvas..
- [ ] Aucun débordement horizontal à 360x740, 720x1280 et desktop.
- [ ] Poster visible avant 3D, CTA utilisable sans attendre le modèle.
- [ ] FPS, poids transféré, draw calls et triangles notés dans le rapport de livraison.
- [ ] Capture finale sans filigrane, texte lisible, produit entier dans le cadre.

## Prérequis et prix honnêtes
React/R3F/drei open source; installation npm à vérifier par projet, non garantie dans le registre local; aucun compte.
- Aucun paiement ni compte ne doit être engagé par cette skill sans accord explicite de l'utilisateur.
- Une skill enseigne la méthode; elle ne remplace ni modèle 3D client, ni appareil de test, ni service payant éventuel.
