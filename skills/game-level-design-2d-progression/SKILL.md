# Level design 2D — progression et lisibilité

Un niveau enseigne sans texte : montrer le danger en sécurité, le faire pratiquer, puis le combiner. La lisibilité (ce qui tue, ce qui aide, où aller) passe avant la décoration.

## Quand l'utiliser

Use when designing 2D levels: teaching through layout, landmarks, pacing, secrets and readable silhouettes for platformer or top-down games. Not for 3D level design or procedural generation systems.

## Méthode

1. Schéma papier/gris d'abord : chemin principal, détours, secrets, points de repos — valider le flux avant l'art.
2. Enseigner par le layout : premier pic visible sans risque, deuxième à franchir facilement, troisième combiné avec un ennemi.
3. Repères visuels (landmarks) : élément unique par zone pour s'orienter ; éviter les couloirs identiques répétés.
4. Langage visuel constant : couleur/forme des dangers, des plateformes solides, des bonus — jamais un danger déguisé en décor sans signal.
5. Rythme : alterner effort et calme ; un passage dur suivi d'une récompense ou d'une vue dégagée.
6. Secrets justes : indice visuel (fissure, pièce isolée) plutôt que mur invisible sans signe ; récompense proportionnée.
7. Chemin principal toujours trouvable : éclairage/contraste guide l'œil ; les détours sont optionnels et signalés comme tels.
8. Longueur calibrée : niveau casual 1-3 min ; si plus long, checkpoints et raccourcis déblocables.
9. Tester en regardant jouer sans aider : noter chaque hésitation > 3 s, c'est un défaut de lisibilité.
10. Retour arrière possible ou assumé : ne pas enfermer le joueur sans sortie ni ressource.
11. Densité d'ennemis par zone plutôt que partout : laisser des espaces de lecture.
12. Exporter les niveaux en données (tilemap/JSON) pour itérer sans recompiler le code.

## Exemple — Structure d'un niveau d'apprentissage

```text
1. Voir le danger en sécurité (pas de mort possible)
2. Le franchir seul, facile
3. Le franchir avec contrainte (temps/ennemi)
4. Récompense + repos
5. Combinaison finale du niveau
```

## Pièges fréquents

- Tutoriel texte long au lieu d'enseignement par le layout.
- Dangers et décor indiscernables : morts vécues comme injustes.
- Couloirs copiés-collés sans repère : joueur perdu.
- Secret sans aucun indice, trouvé seulement par hasard.
- Niveau de 10 minutes sans checkpoint pour un public casual.

## Critères de validation (QA)

- [ ] Testeur neuf finit le niveau sans aide ni explication.
- [ ] Hésitations > 3 s notées et corrigées ou justifiées.
- [ ] Langage visuel danger/bonus/solide constant sur tout le jeu.
- [ ] Chaque nouveauté enseignée en sécurité avant d'être testée.
- [ ] Durée de niveau mesurée dans la cible annoncée.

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
