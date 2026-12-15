---
name: gltf-asset-compression-pipeline
description: "Use when preparing lightweight 3D assets for web games: glTF/GLB, Draco or meshopt geometry compression, KTX2 textures, LODs and validation. Not for sculpting or modelling itself."
---

# glTF Asset Compression Pipeline

Un modèle 3D « beau » de 40 Mo ne charge pas sur mobile. Cette skill transforme les assets en fichiers glTF légers, mesurés et validés, sans dégrader visiblement le rendu.

## Hygiène du modèle source

- Échelle réelle (1 unité = 1 m), origine au sol pour les personnages/props, axes cohérents dans tout le projet.
- Supprimer géométries cachées, doublons, matériaux inutilisés ; nommer meshes et animations proprement.
- Animations : clips courts nommés (`idle`, `walk`, `run`), pas une timeline unique de 30 s.
- Budget triangles par famille : personnage principal, ennemis, props, décor — fixé avant la production.

## Compression géométrie

- Draco : très efficace, décodeur à charger ; meshopt : décompression rapide, bon compromis pour le web.
- Choisir un seul codec par projet, mesurer gain et temps de décodage sur mobile modeste.
- Quantification prudente sur les normales/positions des personnages animés (artefacts de skinning).
- Outils : `gltf-transform` (CLI open source) pour inspecter, optimiser, compresser en chaîne reproductible.

## Textures KTX2

- KTX2/Basis : compression GPU native, mémoire vidéo fortement réduite vs PNG/JPEG décodés.
- Tailles adaptées à la taille écran réelle de l'objet ; atlas pour les props d'un même niveau.
- Cartes normales et rugosité en résolutions inférieures à la couleur quand c'est invisible.
- Mipmaps générées, jamais de texture 4K pour un objet vu de loin.

## LOD et validation

- Niveaux de détail (LOD) pour le décor lointain, bascule par distance avec hystérésis.
- Valider chaque GLB (validateur glTF officiel), vérifier animations et matériaux dans le moteur cible.
- Manifeste d'assets : poids avant/après, triangles, textures — le budget total du jeu est la somme, pas un espoir.

## Exemple / repère concret

```
# Chaîne reproductible (gltf-transform, open source)
# 1) inspecter  2) dédupliquer/pruner  3) compresser
npx gltf-transform inspect hero.glb
npx gltf-transform optimize hero.glb hero-opt.glb \
  --compress meshopt --texture-compress ktx2
```

## Critères de qualité (QA)

- [ ] Chaque asset sous son budget de poids et de triangles, manifeste à jour.
- [ ] Décodage testé sur mobile modeste : pas de gel visible à l'apparition d'un niveau.
- [ ] Aucune texture floue au premier plan, aucune couture d'atlas visible.
- [ ] Animations intactes après compression, vérifiées clip par clip.

## Déroulé pas à pas

1. Cadrer le besoin « glTF Asset Compression Pipeline » : public, appareils cibles, durée de session, budget de poids et de chargement.
2. Prototyper la mécanique ou le système central en version grise, sans assets définitifs, et le faire tester.
3. Mesurer sur l'appareil modeste de référence : fps, mémoire, temps de chargement, avant d'ajouter du contenu.
4. Produire les assets au budget fixé (triangles, textures, audio) et les valider un par un.
5. Brancher l'interface, les réglages et la sauvegarde ; vérifier tactile, clavier et reprise après interruption.
6. Tester en conditions réelles : 4G, luminosité forte, batterie faible, navigation privée si le web est visé.
7. Corriger les blocages d'abord (plantage, perte de progression, contrôle injouable), le polish ensuite.
8. Publier une version datée avec journal des changements et moyen de retour utilisateur.

## Erreurs fréquentes à éviter

- Concevoir sur poste puissant puis découvrir les limites mobiles à la fin.
- Ajouter du contenu avant que la boucle principale soit amusante et stable.
- Promettre un coût, une plateforme ou un délai sans vérifier les conditions en vigueur.
- Négliger le premier écran : si l'utilisateur ne comprend pas en quelques secondes, il part.
- Oublier la pause, la reprise et la sauvegarde dans les tests.
- Copier des assets, musiques ou textes sans licence claire.

## Livrables attendus

- Build jouable testé sur l'appareil cible, avec poids total et temps de chargement mesurés.
- Liste des réglages qualité et de leur effet, choix par défaut justifié.
- Crédits et licences des assets, coûts de plateforme écrits honnêtement.
- Journal des versions et liste des limites connues, sans les cacher.

## Limites honnêtes

- Vérifier les conditions, prix et limites des plateformes à la date du projet : ils évoluent.
- Tester sur un vrai téléphone Android d'entrée de gamme et sur réseau 4G, pas seulement en émulateur.
- Aucun compte, paiement ou publication sans l'accord explicite de l'utilisateur.
- Pas de mécanique de jeu d'argent ni de promesse de gain ou de viralité.
