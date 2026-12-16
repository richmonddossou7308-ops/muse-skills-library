---
name: portrait-toit-ville-nuit-texte-3d-lieu
description: "Use when: créer ou préparer le prompt d'un portrait cinématique de nuit sur un toit de gratte-ciel, personnage appuyé sur un grand texte 3D métallique portant un nom de lieu ou de marque fourni par l'utilisateur, ville illuminée et bokeh derrière. Not for: un géant surréaliste sur monument, un portrait studio fond uni, une affiche produit, ou une personne réelle sans consentement."
---

# Portrait toit de ville la nuit, texte 3D de lieu

Transformer l'idée « personnage calme sur un toit la nuit, bras appuyé
sur le nom du lieu en lettres 3D métalliques » en image lisible,
élégante et clairement mise en scène. Le texte 3D est l'élément
signature : il se lit en une seconde à taille téléphone, ou l'image
est ratée, quelle que soit la beauté du fond.

## Paramètres à fixer avant de générer

Demander seulement ce qui manque, sinon appliquer les valeurs par défaut :

- **Texte 3D** : mot ou nom exact fourni par l'utilisateur — lieu,
  ville, marque personnelle. Jamais un nom repris d'un prompt tiers :
  le mot du prompt d'origine ne se recopie pas. Orthographe confirmée
  lettre par lettre avec l'utilisateur avant génération, casse et
  accents compris. Un seul mot ou deux courts maximum ; au-delà,
  proposer de raccourcir, les lettres longues deviennent illisibles.
- **Personnage** : original décrit, ou photo de référence de [nom]
  ou d'une personne ayant donné un consentement documenté. Posture
  calme, un bras appuyé sur le dessus d'une lettre, regard caméra ou
  vers la ville.
- **Tenue** : par défaut costume noir ouvert sur t-shirt blanc et jean
  bleu. Aucun logo, aucune marque lisible sur les vêtements.
- **Ville et heure** : ville moderne générique ou nommée par
  l'utilisateur, nuit bleue, gratte-ciels illuminés, lumières de rue
  et fenêtres chaudes. Architecture par silhouettes, jamais par
  enseignes ou textes inventés dans le fond.
- **Matière du texte** : métal argenté brossé ou poli, lettres bloc
  épaisses posées sur le toit comme une sculpture. Reflets : lumières
  de la ville génériques uniquement. Aucun logo de réseau social ni
  marque tierce dans les reflets par défaut ; une marque n'entre que
  si l'utilisateur la possède ou l'autorise par écrit.
- **Accessoires optionnels** : rayons lumineux discrets, parachutiste
  lointain en silhouette, hélicoptère flou. Un seul accessoire
  secondaire maximum, jamais de foule, rien qui rivalise avec le texte.
- **Format** : annoncé avant génération. Vertical 9:16 pour réseaux
  sociaux, carré ou 4:5 pour affiche. L'image peut ensuite servir de
  base image-vers-vidéo 720×1280, clips de 5 secondes, si demandé.

## Composition

- Angle légèrement plongeant : on voit la surface du toit, le texte
  sculpture et la ville en contrebas, sans écraser le personnage.
- Personnage et texte occupent les deux tiers bas du cadre ; le
  skyline et le bokeh restent un fond, jamais le sujet.
- Contact crédible : l'avant-bras repose sur le dessus plat d'une
  lettre, ombre portée du bras sur le métal, échelle des lettres
  cohérente avec la taille du personnage, environ hauteur de hanche.
- Bord de toit visible mais sûr dans la mise en scène : personnage en
  retrait du vide, garde-corps ou rebord large. Image artistique,
  jamais une incitation à monter réellement sur un toit.
- Éclairage studio doux sur le personnage, nuit cinématique autour :
  visage lisible, pas de contre-jour qui efface les traits.

## Prompt de génération, par variables

Construire le prompt en remplaçant les variables, jamais en collant un
prompt tiers :

« Portrait photoréaliste cinématique, [personnage], [tenue], debout
calmement sur le toit plat d'un gratte-ciel, un avant-bras appuyé sur
de grandes lettres 3D métalliques argentées formant le mot exact
"[TEXTE]", lettres bloc épaisses posées comme une sculpture, reflets
des lumières de la ville sur le métal, [ville] la nuit derrière,
gratte-ciels illuminés, bokeh doux, angle légèrement plongeant,
éclairage studio doux sur le visage, ombres réalistes, composition
élégante et minimaliste, aucun autre texte, aucun logo. »

Ajouter l'accessoire choisi en une phrase courte. Préciser le format
et, si l'outil le permet, le texte exact entre guillemets une seconde
fois dans les consignes négatives : pas de lettres en plus, pas de
lettres manquantes, pas de texte dans le fond.

## Contrôle qualité avant livraison

1. **Texte** : chaque lettre relue une par une contre le mot confirmé.
   Une seule lettre fausse, doublée ou fondue = rejet et régénération,
   jamais de retouche qui laisse un doute. Lisible réduit à taille
   téléphone.
2. **Personnage** : visage fidèle à la référence si photo fournie,
   mains et doigts corrects sur le métal, bras en contact réel avec la
   lettre, pas de membre fusionné avec le texte.
3. **Marques** : aucun logo tiers dans les reflets, les vêtements ou
   le fond. Aucun prix, contact ou date inventé.
4. **Cohérence** : ombres dans le même sens, reflets du métal accordés
   aux lumières du fond, perspective du toit et des lettres alignée.
5. **Coins et bords** : aucun filigrane, aucune signature, texte non
   coupé par le cadre, marge de sécurité pour un recadrage vertical.
6. **Sécurité de la scène** : personnage en retrait du bord, mise en
   scène assumée, rien qui ressemble à un défi réel en hauteur.

## Variantes sobres

- Jour doré : même sculpture, ciel d'aube, métal plus chaud.
- Lieu d'origine : nom de la ville de l'utilisateur, skyline adapté
  sans copier une enseigne réelle.
- Duo marque : texte 3D plus petit, portrait vectoriel du personnage
  sur un mur voisin — voir la skill portrait plein corps duo vectoriel.
- Version vidéo : partir de l'image validée, clip image-vers-vidéo
  720×1280 de 5 secondes, léger travelling avant, texte immobile et
  lisible pendant tout le clip, aucun filigrane.

## Livraison

Annoncer format et dimensions réels de l'image produite, montrer le
texte en gros plan si un doute subsiste, et livrer un lien direct
téléchargeable quand l'aperçu du chat peut échouer. Ne jamais
présenter une image au texte non vérifié comme terminée.
