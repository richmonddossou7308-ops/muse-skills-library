# PixiJS — atlas, batching et particules

PixiJS rend des milliers de sprites si les textures partagent un même atlas (un seul draw call par lot). Le piège classique : 200 images séparées = 200 draw calls et un téléphone qui chauffe.

## Quand l'utiliser

Use when optimizing a PixiJS 2D game with texture atlases, sprite batching, ParticleContainer, culling and resolution scaling. Not for Phaser scenes/physics or general PixiJS introduction.

## Méthode

1. Regrouper les sprites d'une scène dans un atlas (TexturePacker, free-tex-packer ou script maison) : un PNG + JSON, chargé via Assets.load.
2. Créer les sprites depuis les textures de l'atlas (texture.frames / Spritesheet), jamais depuis des images individuelles pour les éléments répétés.
3. Garder les sprites du même atlas adjacents dans l'arbre d'affichage : alterner atlas A/B/A casse le batching.
4. ParticleContainer pour les particules homogènes (même texture, pas d'enfants interactifs) : des dizaines de milliers de particules possibles.
5. Pool de sprites : réutiliser les objets Sprite plutôt que create/destroy en boucle (projectiles, pièces, effets).
6. Culling : visible=false hors écran (ou calcul par grille) ; PixiJS ne cull pas automatiquement tout.
7. Résolution : renderer resolution = min(devicePixelRatio,2), autoDensity true ; textures @2x seulement si l'écran cible le justifie.
8. Filtres (blur, glow) avec parcimonie : chaque filtre = render target ; préférer des sprites pré-rendus pour les halos fixes.
9. Texte : BitmapText pour les scores qui changent chaque frame, Text classique pour les menus statiques.
10. Précharger par scène et décharger les atlas des niveaux terminés sur mémoire faible (Assets.unload) avec prudence.
11. Mesurer : compteur de draw calls / FPS en debug, tester sur Android d'entrée de gamme, pas seulement desktop.
12. Antialiasing et scaleMode : NEAREST pour pixel art net, LINEAR pour illustration lisse — choix par texture, documenté.

## Exemple — Atlas + pool

```js
const sheet = await Assets.load('atlas.json');
const tex = sheet.textures['piece.png'];
const pool=[];
function obtenirPiece(){
  const s = pool.pop() ?? new Sprite(tex);
  s.visible=true; return s;
}
function libererPiece(s){ s.visible=false; pool.push(s); }
```

## Pièges fréquents

- Une image par sprite : draw calls qui explosent, FPS qui s'effondre sur mobile.
- Alterner les atlas dans l'arbre : batching cassé sans le voir.
- Filtre blur sur tout l'écran en permanence.
- Text mis à jour chaque frame pour un score : re-rendu canvas coûteux.
- Textures 2048px pour des icônes 64px : mémoire gaspillée.

## Critères de validation (QA)

- [ ] Draw calls comptés et stables sur la scène la plus chargée.
- [ ] 60 FPS (ou 30 stables) sur téléphone d'entrée de gamme testé.
- [ ] Particules en ParticleContainer/pool, aucune allocation par frame visible au profilage.
- [ ] Pixel art net ou illustration lisse selon le choix documenté.
- [ ] Mémoire stable après 3 changements de niveau.

## Livrable attendu

Un résultat jouable/testable accompagné des mesures de la section QA, des paramètres choisis et de leurs raisons. Signaler honnêtement ce qui n'a pas pu être testé (appareil, réseau, navigateur) plutôt que de l'affirmer.

## Journal de réglage à tenir

- Noter chaque paramètre modifié, sa valeur avant/après et l'effet observé.
- Ne changer qu'un paramètre à la fois entre deux tests comparables.
- Conserver les captures ou mesures qui justifient le réglage final.
- Revenir en arrière si une mesure se dégrade, même si l'intuition dit le contraire.
- Dater les décisions pour pouvoir expliquer le choix plus tard.

## Avant de livrer

- Relire la demande initiale et cocher chaque exigence une par une.
- Tester le parcours complet depuis un état vierge (cache vidé, première visite).
- Vérifier le comportement en cas d'erreur : asset manquant, connexion coupée, écran tourné.
- Confirmer qu'aucun compte, paiement ou service externe n'est requis sans accord explicite.
- Résumer en quelques lignes : ce qui est fait, ce qui est mesuré, ce qui reste incertain.
