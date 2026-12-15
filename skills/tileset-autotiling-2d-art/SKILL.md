# Tilesets 2D — autotiling et lisibilité

L'autotiling choisit automatiquement la bonne tuile de bord selon les voisines : le level designer peint des masses, les contours se dessinent seuls. Il faut le bon jeu de tuiles et des règles testées.

## Quand l'utiliser

Use when creating 2D tilesets with autotiling rules (blob/Wang), transitions, collision readability and export to Tiled/Phaser. Not for 3D terrain or texture painting.

## Méthode

1. Choisir le système : 9-slice simple (coins+bords) pour débuter, blob 47 tuiles pour des contours complets, Wang pour des transitions entre terrains.
2. Dessiner d'abord la tuile pleine et les bords droits, puis les coins intérieurs/extérieurs — ce sont eux qui manquent toujours.
3. Grille de test : peindre toutes les configurations de voisinage (îlot, trou, diagonale, couloir d'1 tuile) et vérifier chaque raccord.
4. Contraste de lecture : le sol jouable se distingue du fond par valeur/couleur ; les bords de plateforme sont l'élément le plus lisible.
5. Variations de tuiles pleines (3-4 variantes) réparties pseudo-aléatoirement pour éviter l'effet papier peint, sans nuire à la lisibilité.
6. Transitions entre terrains (herbe->sable) en tuiles de bord dédiées ou en couche de décor par-dessus.
7. Collision alignée sur le visuel : ce qui semble solide l'est, ce qui semble traversable l'est ; marquer collides dans Tiled par propriété.
8. Échelle cohérente : tuile 32 px avec personnage ~48 px, détails ni trop fins (illisibles sur mobile) ni trop gros.
9. Palette limitée et partagée entre tileset, sprites et fond pour une image unifiée.
10. Export : PNG + tuiles nommées/ordonnées pour Tiled, propriétés de collision remplies, fichier source conservé.
11. Tester sur fond clair et sombre, en plein soleil mobile simulé (luminosité réduite) : les bords doivent rester visibles.
12. Documenter les règles d'autotiling choisies pour que le prochain niveau réutilise le même système.

## Exemple — Configurations à tester

```text
[ ] îlot 1 tuile   [ ] trou 1 tuile   [ ] couloir 1 tuile
[ ] coin intérieur [ ] coin extérieur [ ] diagonale
[ ] bord sous plateforme one-way      [ ] transition terrain
```

## Pièges fréquents

- Coins intérieurs oubliés : trous visuels dans les angles rentrants.
- Fond aussi contrasté que le sol : on ne sait pas où marcher.
- Tuile pleine unique répétée : effet papier peint immédiat.
- Collision qui ne suit pas le dessin : murs invisibles ou sols fantômes.
- Détails trop fins, invisibles sur téléphone.

## Critères de validation (QA)

- [ ] Grille de toutes les configurations peinte et validée sans trou.
- [ ] Sol/bord/fond distinguables en 1 seconde sur capture réduite.
- [ ] Collision conforme au visuel sur un niveau de test complet.
- [ ] Variations présentes sans casser la lecture.
- [ ] Tileset exporté avec propriétés, prêt pour Tiled/Phaser.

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
- Peindre une carte de démonstration complète avant de valider le tileset.
- Les bords de plateforme portent la lecture du saut : les soigner en premier.
- Une tuile de décor ne doit jamais ressembler à une tuile de danger.
