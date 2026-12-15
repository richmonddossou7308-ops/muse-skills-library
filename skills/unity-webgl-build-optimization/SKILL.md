---
name: unity-webgl-build-optimization
description: "Use when preparing a Unity game for WebGL: build size, compression, memory, input, mobile browser limits and honest licence costs. Not for native Unity builds or Godot projects."
---

# Unity WebGL Build Optimization

Unity exporte vers WebGL, mais le navigateur n'est pas une console : mémoire, chargement et saisie tactile imposent des choix dès le prototype. Cette skill couvre l'optimisation du build web et les coûts réels.

## Licence et coûts honnêtes

- Unity Personal : gratuit sous un seuil de revenus/financement annuel (vérifier le seuil et les conditions en vigueur sur le site Unity avant tout engagement commercial).
- Au-delà du seuil : plans payants par siège (Pro/Enterprise) ; les conditions ont changé plusieurs fois, ne jamais promettre un prix de mémoire.
- Pas de redevance par vente dans le modèle actuel, mais vérifier les termes du moment : ils font foi, pas cette skill.
- Stores et hébergement en sus ; un build WebGL peut être hébergé en statique (itch.io, CDN) sans frais de plateforme Unity.

## Poids et chargement

- Compression Brotli du build, hébergeur servant les bons `Content-Encoding` ; sinon le navigateur décompresse lentement en JavaScript.
- `Strip Engine Code`, exclusion des modules inutiles, textures compressées (ASTC/ETC2 selon cible), audio Vorbis/MP3 selon plateforme.
- Addressables ou bundles pour charger les niveaux à la demande plutôt qu'un monolithe initial.
- Écran de chargement Unity personnalisé avec progression réelle et message d'erreur compréhensible.

## Mémoire et rendu mobile

- Plafond mémoire WebGL : tester sur un téléphone modeste, surveiller les fermetures d'onglet (OOM) sur iOS Safari.
- Pipeline URP, ombres limitées, pas de post-traitement lourd par défaut ; résolution de rendu plafonnée.
- Éviter les allocations par frame (GC WebGL coûteux) : pools d'objets pour projectiles et effets.

## Entrées et navigateur

- Souris/clavier et tactile testés séparément ; le plein écran et le verrouillage du pointeur exigent un geste utilisateur.
- Sauvegarde `PlayerPrefs`/IndexedDB : tester la persistance et la navigation privée.
- Gérer la perte de focus et la reprise sans saut de physique.

## Exemple / repère concret

```
// Réglages à vérifier dans Player Settings > WebGL :
// - Compression Format: Brotli (hébergeur compatible)
// - Strip Engine Code: activé, Managed Stripping: High (tester)
// - Memory Size: au plus juste, testé sur mobile modeste
// - Run In Background: désactivé pour les jeux d'action
```

## Critères de qualité (QA)

- [ ] Build testé sur Chrome Android modeste et Safari iOS, pas seulement en éditeur.
- [ ] Poids total téléchargé avant jouabilité mesuré et communiqué au client.
- [ ] Licence Unity vérifiée à la date du projet, seuil de revenus documenté.
- [ ] Aucun crash mémoire sur 10 minutes de jeu continu.

## Déroulé pas à pas

1. Cadrer le besoin « Unity WebGL Build Optimization » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
