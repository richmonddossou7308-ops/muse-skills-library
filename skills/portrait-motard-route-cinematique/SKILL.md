---
name: portrait-motard-route-cinematique
description: "Use when: créer ou préparer un portrait/affiche de motard sur route (moto sportive ou roadster, route forestière ou paysage, angle bas cinématique, style photoshoot) à partir d'une description ou d'une photo de référence autorisée. Not for: publicité produit moto de marque sans autorisation, conduite dangereuse ou cascade, portrait studio sans moto, ni vidéo (image de base seulement, à animer ensuite en image-vers-vidéo)."
---

# Portrait motard sur route, style photoshoot cinématique

Transforme une demande du type « homme sur moto noire, route
forestière, angle bas, cinématique » en image utilisable : sujet
reconnaissable, moto cohérente, sécurité routière respectée, aucune
marque copiée par défaut.

## Entrées à fixer avant de générer

- **Conducteur** : personnage original décrit, ou photo de [nom] /
  d'une personne avec consentement documenté. Apparence paramétrée
  (coiffure, barbe ou rasé de près selon le sujet réel — ne jamais
  imposer une barbe à un sujet rasé, ni l'inverse), tenue paramétrée
  (chemise, jean, sneakers, gants, veste).
- **Moto** : type et couleur paramétrés (sportive carénée, roadster,
  trail…), **générique sans logo ni nom de modèle par défaut**. Un
  modèle précis d'une marque (type Yamaha R15) seulement si le client
  l'autorise et fournit la référence ; sinon silhouette équivalente,
  aucun badge lisible.
- **Décor** : route et paysage paramétrés (forêt, côte, ville,
  désert), heure et lumière (matin, heure dorée, nuit), météo.
- **Variante lifestyle jour à l'arrêt (225)** : adulte appuyé à une moto
  roadster rouge et noire générique sans logo, chemise bordeaux et jean
  baggy délavé paramétrés, casque intégral noir tenu posé sur le
  réservoir, golden hour lumière tamisée arbres verts, plein corps
  moyen, moto stationnée clairement à l'arrêt.
- **Format annoncé avant génération** : vertical 720×1280 par défaut
  pour les réseaux, ou format demandé explicitement. Lisibilité à
  taille téléphone : sujet et moto entiers dans le cadre, rien
  d'essentiel coupé aux bords.

## Sécurité routière, non négociable

- **En conduite réelle : casque homologué porté et fermé par défaut**,
  mains sur le guidon, regard sur la route, trajectoire normale.
- Sans casque (lunettes de soleil, cheveux visibles) seulement en
  **pose à l'arrêt clairement lisible** : moto stationnée, béquille ou
  pied au sol, décor studio ou bord de route. Jamais présenté comme
  une conduite en cours.
- Aucun encouragement à la conduite dangereuse : pas de wheeling,
  pas de vitesse suggérée excessive, pas de dépassement risqué, pas
  de téléphone en main.

## Construction du prompt

Assembler par variables, dans cet ordre : sujet et apparence fidèle à
la référence → tenue → moto générique (type, couleur, aucun logo) →
pose et sécurité (casque si conduite, ou arrêt net si pose) → route
et paysage → lumière et heure → caméra (angle bas légèrement
distant, focale, profondeur de champ) → style (photoréaliste,
cinématique, textures réelles) → contraintes négatives (pas de
texte, pas de plaque lisible, pas de logo, pas de filigrane, pas de
membre supplémentaire).

L'angle bas légèrement distant donne la présence « photoshoot » sans
déformer : garder les roues rondes, la fourche et le bras oscillant
dans un axe cohérent, la chaîne du bon côté, les ombres portées dans
le sens de la lumière, et un flou de mouvement léger sur le fond
seulement si la moto roule — jamais sur le visage ni les mains.

## Contrôle qualité avant livraison

1. **Identité** : visage conforme à la référence autorisée, apparence
   (barbe/rasé, coiffure) respectée, pas de sosie d'une autre
   personne.
2. **Anatomie et prise** : deux mains sur le guidon (ou pose d'arrêt
   cohérente), doigts complets, jambes et pieds sur les repose-pieds.
3. **Moto** : deux roues rondes et alignées, chaîne et disque de
   frein plausibles, aucun logo/texte/plaque inventé, reflets
   cohérents avec la lumière.
4. **Sécurité lisible** : casque fermé si conduite, ou arrêt évident
   si sans casque ; rien qui suggère une cascade.
5. **Cadre** : sujet entier visible, coins sans filigrane, contraste
   suffisant à taille téléphone, aucun texte parasite.

Rejet ciblé : régénérer seulement l'élément fautif (main, roue,
logo apparu, casque absent en conduite) plutôt que tout refaire au
hasard ; deux échecs sur le même point = changer d'angle ou
simplifier la pose.

## Suite possible

L'image validée sert d'image de base à un clip image-vers-vidéo de
5 secondes en 720×1280, sans filigrane, si [nom] le demande :
mouvement lent de caméra ou avancée régulière, jamais de cascade
ajoutée. Livraison avec lien direct téléchargeable, format et
dimensions mesurés annoncés.
