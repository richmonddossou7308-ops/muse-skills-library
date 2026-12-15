---
name: score-slop-diff
description: "Use when: noter petit/moyen/grand le travail évitable et de faible confiance qu'un diff ajoute (duplication, complexité, hors-périmètre, tests faibles, bruit de commentaires). Not for: bugs (revue-diff-invariants-regressions) ni nettoyage automatique (deslop)."
---

# Score de slop d'un diff — petit / moyen / grand

Définition de travail : le slop est du travail **évitable et de faible
confiance** ajouté par le changement — il crée des bugs, de la relecture ou
de la maintenance futurs sans servir l'intention. On juge le diff net final
(base→tête), pas l'historique des commits, ni l'auteur (humain ou agent).

## Mesures d'abord

`python3 scripts/slop-metrics.py <base> <tête>` donne : churn par fichier,
part de commentaires ajoutés, fichiers hors des zones annoncées, lignes
dupliquées approchées, tests ajoutés vs code ajouté. Les mesures orientent
la lecture ; elles ne notent pas toutes seules.

## Signaux à chercher dans le diff

1. **Hors périmètre** : refonte, renommage massif ou « amélioration » non
   demandée mélangée au correctif ; fichiers touchés sans lien avec
   l'intention. C'est le signal le plus coûteux en relecture.
2. **Duplication de système** : nouvelle fonction/utilitaire/composant alors
   que le repo a déjà l'équivalent (chercher avant de conclure) ; copie d'un
   bloc avec micro-variations ; deuxième source de vérité pour une donnée.
3. **Complexité gratuite** : abstraction à un seul usage, options jamais
   utilisées, généralisation spéculative, couches de passage sans logique,
   gestion d'erreurs pour des cas impossibles dans ce code.
4. **Hypothèses fausses** : convention du repo ignorée (nommage, erreurs,
   journalisation, style d'API), API inventée ou mal comprise, règle métier
   supposée au lieu d'être lue dans le code existant.
5. **Tests faibles** : tests qui recopient l'implémentation, assertions
   vagues, couverture du chemin heureux seulement pour un changement risqué,
   ou au contraire énorme suite pour un changement trivial.
6. **Bruit** : commentaires qui répètent la ligne suivante, narrent le
   changement (« nouveau : … »), ou expliquent ce que la convention rend
   évident ; code mort, imports inutilisés, drapeaux jamais activés.
7. **Défenses anormalement lourdes** : vérifications répétées sur des chemins
   déjà validés, conversions de type forcées pour faire taire le compilateur.

## Notation

Trois facteurs, chacun faible/moyen/fort, puis note globale :
- **Gravité** : combien ça peut casser ou alourdir durablement.
- **Prévalence** : quelle part du diff est concernée.
- **Évitabilité** : le repo offrait-il déjà la voie simple/établie ?

Seuils :
- **Petit** : signaux isolés, <10 % du churn concerné, aucun système dupliqué,
  périmètre respecté. Fusionnable avec remarques.
- **Moyen** : un signal fort ou plusieurs moyens, 10–30 % du churn, ou tests
  faibles sur un changement risqué. Nettoyage demandé avant fusion si le
  repo est en production ([boulangerie], concours, DOXAMI).
- **Grand** : duplication de système, hors-périmètre dominant (>30 % du
  churn), hypothèse fausse structurante, ou complexité qui exigera une
  réécriture. Bloqué : réduire le diff ou le découper, puis re-noter.
- Un diff minuscule peut être « grand » (une mauvaise abstraction centrale) ;
  un gros diff mécanique (migration régulière) peut être « petit ».

## Ce qui n'est pas du slop

Code défensif à une vraie frontière (entrée utilisateur, paiement, webhook),
commentaire expliquant un *pourquoi* non évident, duplication assumée et
documentée pour découpler deux modules, test de régression ciblé même long.
Ne pas pénaliser le style différent si le repo n'a pas de convention établie.

## Sortie et boucle

Chaque signal cité : fichier:ligne, catégorie, alternative établie du repo
(preuve : où elle existe déjà), effort de nettoyage estimé (minutes/heures).
Après nettoyage, re-mesurer et re-noter le diff net ; la note ne baisse que
si le churn fautif a réellement disparu, pas s'il a été déplacé.

```
Slop: PETIT|MOYEN|GRAND — gravité/prévalence/évitabilité: f/m/F
Churn: +A/−D, N fichiers, hors-périmètre: X %
Signaux: [catégorie] fichier:ligne — alternative du repo — nettoyage
Décision: fusionner|nettoyer d'abord|découper/réduire
```

Appliquer avant déploiement sur [chaîne] (éviter les couches d'outils en double),
[boulangerie]/concours (pas de refonte mélangée à un correctif de paiement) et
DOXAMI (pas de second système d'auth à côté de l'existant).
