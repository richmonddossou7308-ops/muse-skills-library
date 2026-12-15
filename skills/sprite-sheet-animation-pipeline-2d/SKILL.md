# Sprites 2D — pipeline d'animation et atlas

Un sprite propre, c'est un pivot constant, des frames nommées et un atlas exporté proprement. La plupart des 'bugs d'animation' sont des pivots qui bougent ou des frames mal triées.

## Quand l'utiliser

Use when producing 2D sprite sheets and atlases: frame timing, pivots, trimming, naming, export for Phaser/PixiJS/Canvas. Not for 3D rigging or video editing.

## Méthode

1. Définir la taille de frame et le pivot (pieds au centre bas pour un personnage au sol) avant de dessiner ; le pivot ne change jamais dans une animation.
2. Nommer les frames de façon triable : perso_course_01..08, perso_saut_01..04 ; le tri alphabétique doit donner l'ordre de lecture.
3. Timing par animation : course 10-12 fps, idle 6-8 fps, attaque avec frames clés tenues plus longtemps (hit-stop visuel).
4. Éviter le 'pied qui glisse' : vitesse de déplacement accordée à la longueur de pas de l'animation de course.
5. Trimming avec offset conservé à l'export (atlas JSON) pour ne pas déplacer le pivot ; vérifier dans le moteur, pas seulement dans l'outil.
6. Padding entre frames (2 px) et extrusion des bords pour éviter les fuites de couleur des voisines en filtrage linéaire.
7. Puissances de deux pour l'atlas si la cible mobile ancienne l'exige ; sinon atlas compact, taille max 2048 pour compatibilité.
8. Pixel art : scaleMode NEAREST, échelle entière à l'affichage ; illustration : LINEAR et frames plus grandes.
9. Variantes de couleur par teinte (tint) plutôt que dupliquer les frames quand le design le permet.
10. Feuille de contact de contrôle : toutes les animations en grille, relues à vitesse réelle avant intégration.
11. Source éditable conservée (Aseprite/PSD) à côté de l'atlas exporté ; régénérer, jamais retoucher le PNG d'atlas.
12. Budget mémoire : estimer atlas x4 octets/pixel ; découper par niveau si dépassement mobile.

## Exemple — Convention de nommage

```text
perso_idle_01..06   8 fps  boucle
perso_course_01..08 12 fps boucle
perso_saut_01..04   10 fps sans boucle
perso_attaque_01..05 frames 3 tenue 120 ms
pivot : centre-bas, identique partout
```

## Pièges fréquents

- Pivot qui change entre frames : personnage qui saute sur place.
- Frames nommées 1,10,2 : ordre d'animation cassé au tri.
- Pas de padding : halos de la frame voisine en jeu.
- Vitesse de course désaccordée du pas : effet patinage.
- Retoucher l'atlas exporté au lieu de la source.

## Critères de validation (QA)

- [ ] Pivot identique vérifié sur toutes les animations du personnage.
- [ ] Animations relues à vitesse réelle dans le moteur cible.
- [ ] Aucune fuite de couleur entre frames à l'écran.
- [ ] Atlas + JSON chargés sans frame manquante ni nom dupliqué.
- [ ] Sources éditables archivées avec l'export.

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
