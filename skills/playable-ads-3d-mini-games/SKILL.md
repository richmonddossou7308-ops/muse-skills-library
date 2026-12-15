---
name: playable-ads-3d-mini-games
description: "Use when building a playable ad or ultra-light 3D mini-game for social ads and landing pages: strict size limits, instant start, end card and store CTA. Not for full games."
---

# Playable Ads 3D Mini Games

Une playable ad est une démo de 15–30 secondes qui doit charger instantanément dans un flux social. Les contraintes de poids et de démarrage dominent toutes les décisions techniques.

## Contraintes d'abord

- Vérifier les limites de la régie visée (poids max souvent de quelques Mo, format HTML5 autonome) avant de produire.
- Un seul fichier ou un paquet minimal, aucun appel réseau superflu, assets intégrés et compressés.
- Démarrage sans clic quand la régie l'autorise, sinon premier geste = début du jeu, jamais un menu.

## Conception 30 secondes

- Objectif visible immédiatement, réussite possible en 15 s, échec doux qui donne envie de réessayer.
- Tutoriel intégré au geste : flèche animée, main fantôme, première action guidée.
- Fin : écran de fin (end card) avec bénéfice produit et CTA boutique/site, bouton de rejouer secondaire.
- Le gameplay montré doit ressembler au produit réel : une playable trompeuse détruit la confiance et peut être refusée.

## Technique légère

- 3D simplifiée : peu d'objets, matériaux simples, pas d'ombres coûteuses, résolution plafonnée.
- Son seulement après interaction et jamais indispensable à la compréhension.
- Tester dans le conteneur réel de la régie (aperçu) sur Android modeste et iOS.

## Mesure

- Événements : impression, premier geste, objectif atteint, clic CTA — comparer aux vidéos classiques du même produit.
- Itérer sur les 3 premières secondes : c'est là que se joue le taux d'engagement.

## Exemple / repère concret

```
0-3 s : objectif + geste guidé | 3-20 s : action + récompense
20-30 s : victoire proche -> end card + CTA produit
```

## Critères de qualité (QA)

- [ ] Poids sous la limite de la régie, vérifié sur le fichier livré.
- [ ] Jouable sans son, sans compte, sans chargement visible.
- [ ] End card claire, CTA unique, lien de destination testé.
- [ ] Aperçu régie validé sur Android modeste et iOS.

## Déroulé pas à pas

1. Cadrer le besoin « Playable Ads 3D Mini Games » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
