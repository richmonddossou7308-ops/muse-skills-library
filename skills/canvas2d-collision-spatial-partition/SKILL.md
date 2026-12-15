# Canvas 2D — collisions et partition spatiale

Tester toutes les paires coûte O(n²) : 500 entités = 125 000 tests par frame. Une grille spatiale (spatial hash) ramène chaque entité à ses voisines de cellule.

## Quand l'utiliser

Use when implementing AABB/circle collision, broad-phase spatial hashing or quadtree, and swept tests against tunneling in a 2D web game. Not for full rigid-body physics engines.

## Méthode

1. Choisir la forme par entité : AABB pour plateformes/caisses, cercle pour projectiles/personnages ronds ; ne pas mélanger sans fonction dédiée cercle-AABB.
2. Broad phase grille uniforme : taille de cellule ≈ 2x la plus grande entité courante ; clé 'cx,cy' dans une Map, reconstruite chaque frame (pas de mise à jour incrémentale complexe).
3. Insérer chaque entité dans toutes les cellules que son AABB recouvre (grandes entités multi-cellules).
4. Narrow phase seulement sur les paires candidates, avec déduplication (id croissant) pour ne pas tester deux fois.
5. Résolution AABB : calculer le chevauchement min sur x/y, pousser sur l'axe minimal, annuler la vélocité sur cet axe.
6. Tunneling : si vitesse*dt > épaisseur du mur, sous-pas de simulation ou test balayé (segment contre AABB) pour les projectiles rapides.
7. Couches/masques de collision : bits catégorie/masque (joueur, ennemi, projectile, décor) pour ignorer les paires inutiles dès la broad phase.
8. Triggers vs solides : même détection, résolution différente (événement sans poussée) — drapeau isTrigger.
9. Éviter les allocations : réutiliser les tableaux de cellules (length=0) et un pool de paires.
10. Profilage avant optimisation : n'entités réel du jeu d'abord ; < 100 entités, la boucle naïve suffit et reste plus simple.
11. Ordre déterministe : trier ou itérer dans un ordre stable si le gameplay dépend de l'ordre de résolution.
12. Tests unitaires des cas limites : contact exact bord à bord, entité plus grande qu'une cellule, vitesse nulle, chevauchement total.

## Exemple — Spatial hash minimal

```js
const CELL=64, grille=new Map();
function inserer(e){
  const x0=Math.floor(e.x/CELL), x1=Math.floor((e.x+e.w)/CELL);
  const y0=Math.floor(e.y/CELL), y1=Math.floor((e.y+e.h)/CELL);
  for(let cx=x0;cx<=x1;cx++) for(let cy=y0;cy<=y1;cy++){
    const k=cx+','+cy;
    if(!grille.has(k)) grille.set(k,[]);
    grille.get(k).push(e);
  }
}
```

## Pièges fréquents

- Cellule trop petite : une entité dans 16 cellules, pire que naïf.
- Tester la même paire via 4 cellules : dégâts appliqués 4 fois.
- Résolution qui pousse sur le mauvais axe : éjection verticale bizarre.
- Projectile rapide qui traverse un mur fin entre deux frames.
- Optimiser avant de mesurer : complexité sans gain.

## Critères de validation (QA)

- [ ] Aucune traversée de mur à vitesse maximale du jeu.
- [ ] Dégâts/événements déclenchés une seule fois par contact.
- [ ] Temps de collision mesuré avant/après sur la scène la plus dense.
- [ ] Cas limites unitaires verts (bord exact, multi-cellules).
- [ ] Masques respectés : projectiles alliés ignorent le joueur.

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
