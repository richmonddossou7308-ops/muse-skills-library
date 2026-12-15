---
name: godot-web-export-game
description: "Use when building a Godot game for web export: scenes, nodes, GDScript, physics, HTML5 export limits and hosting. Not for Unity or native-only Godot builds."
---

# Godot Web Export Game

Godot est gratuit et open source (licence MIT), sans redevance sur les revenus. L'export web (HTML5/WebAssembly) est puissant mais contraint : cette skill cadre ces limites dès la conception.

## Conception orientée nœuds

- Arbre de scènes : une scène par écran et par entité réutilisable, instanciée plutôt que dupliquée.
- Signaux pour découpler (santé → HUD, ramassage → score) ; groupes pour les familles d'objets.
- GDScript typé (`var speed: float`) pour attraper les erreurs tôt ; C# possible mais export web plus limité selon les versions — vérifier avant de choisir.
- Autoloads (singletons) réservés à l'état global réel : partie, sauvegarde, audio.

## Physique et niveaux

- Corps cinématiques pour le joueur (`CharacterBody3D`), statiques pour le décor, zones (`Area3D`) pour les déclencheurs.
- Couches/masques de collision nommés et documentés ; formes simples, jamais de collision sur mesh détaillé mobile.
- Niveaux construits avec des scènes modulaires et des `GridMap`/tuiles quand le décor se répète.

## Export web : limites honnêtes

- L'export HTML5 exige un hébergement servant les bons en-têtes (isolation cross-origin pour les threads selon la version) : tester sur l'hébergeur réel, pas seulement en local.
- Poids initial conséquent (moteur WebAssembly) : écran de chargement, compression serveur (gzip/brotli), assets allégés.
- Rendu web : privilégier le moteur de rendu compatible/mobile, éviter les effets lourds, tester sur GPU mobile modeste.
- Audio : débloquer au premier geste utilisateur ; sauvegarde via le système de fichiers virtuel/IndexedDB, tester la persistance.

## Coûts

- Godot : 0 €, MIT, aucun compte obligatoire, aucune redevance. Les coûts éventuels sont l'hébergement et les assets achetés.
- Publier sur itch.io ou un hébergement statique ; vérifier les en-têtes requis par la version exportée.

## Exemple / repère concret

```
# player.gd — déplacement CharacterBody3D
var speed := 6.0
func _physics_process(delta):
    var input_dir := Input.get_vector("left","right","up","down")
    velocity.x = input_dir.x * speed
    velocity.z = input_dir.y * speed
    move_and_slide()
```

## Critères de qualité (QA)

- [ ] Build web testé sur l'hébergeur final, en-têtes vérifiés, aucun écran noir.
- [ ] Chargement mesuré en 4G : temps avant première interaction connu.
- [ ] Sauvegarde persistante après rechargement, testée en navigation privée.
- [ ] 60 fps visés sur mobile modeste, effets dégradables par réglage qualité.

## Déroulé pas à pas

1. Cadrer le besoin « Godot Web Export Game » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
