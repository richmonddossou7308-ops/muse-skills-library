---
name: affiche-personnage-produit-geant-surrealiste
description: "Use when: créer une affiche publicitaire surréaliste hyper-réaliste où une personne identifiable, d'après sa photo de référence, est assise ou perchée sur un produit géant générique ou autorisé, entourée d'éclaboussures et d'ingrédients flottants paramétrés. Not for: reproduire le logo ou l'étiquette d'une marque tierce, un portrait sans produit, une fiche produit fidèle au packshot réel, ou une vidéo."
---

# Affiche personnage sur produit géant surréaliste

## But

Produire une image publicitaire surréaliste où l'échelle impossible est le
message : la personne, reconnaissable d'après sa photo, semble minuscule ou
de taille normale face à un produit devenu monument, dans un univers de
saveur cohérent. La composition doit rester lisible en une seconde sur un
téléphone : visage, produit, puis accessoires.

## Quand l'utiliser, quand l'éviter

- Utiliser pour : boisson, glace, snack, cosmétique ou tout produit dont la
  saveur, la matière ou l'ingrédient principal peut devenir un décor.
- Utiliser quand l'utilisateur fournit une photo de référence de la personne
  et veut se voir, ou voir un modèle consenti, dans la scène.
- Ne pas utiliser pour une fiche catalogue : là, le produit réel et son
  étiquette exacte priment, sans déformation d'échelle.
- Ne pas utiliser pour copier une affiche existante ni l'identité visuelle
  d'une marque tierce.

## Entrées requises

| Variable | Rôle | Défaut prudent |
| --- | --- | --- |
| `photo_personne` | Référence d'identité et de visage | Aucun : demander la photo |
| `consentement` | La personne est l'utilisateur ou a consenti | À confirmer si ce n'est pas lui |
| `produit` | Type d'objet géant : canette, pot, bouteille, burger, flacon | Canette générique |
| `marque` | Nom affiché sur l'étiquette, si autorisé | Aucune marque, étiquette abstraite |
| `saveur` | Saveur ou parfum qui dicte accessoires et couleurs | À demander |
| `couleurs` | Deux couleurs dominantes maximum | Dérivées de la saveur |
| `tenue` | Vêtement de la personne | Tenue simple accordée à la palette |
| `accessoires` | Fruit, glace, bonbons, gouttelettes, feuilles, glaçons | Trois familles maximum |
| `texte` | Titre court éventuel, mot pour mot | Aucun texte |
| `format` | Rapport et usage : portrait, carré, paysage | Portrait 4:5 ou 9:16 selon canal |

Questions minimales si une entrée manque : qui est sur la photo et le
consentement est-il acquis, quel produit et quelle saveur, marque autorisée
ou étiquette générique, texte exact ou aucun texte, format du canal visé.
Ne jamais combler un prix, un contact, une date ou une promesse.

## Règle marque, non négociable

- Par défaut, le produit est générique : forme reconnaissable du type
  d'objet, étiquette inventée propre, aucune lettre, aucun logo, aucune
  vague, aucune typographie copiée d'une marque connue.
- Un nom de marque n'apparaît que si c'est la marque de l'utilisateur ou
  celle d'un client avec autorisation documentée ; le nom est alors écrit
  mot pour mot, une seule fois, et vérifié lettre par lettre au contrôle.
- Si l'utilisateur nomme une marque tierce célèbre, proposer l'équivalent
  générique de même famille de produit et de couleurs, et expliquer en une
  phrase que l'étiquette copiée exposerait la publication.
- Les accessoires doivent correspondre à la saveur annoncée : pas de fruit
  que le produit ne contient pas, pas de couleur qui contredit le parfum.

## Composition et échelle

- Le produit géant occupe le centre et environ deux tiers de la hauteur ;
  sa forme reste lisible malgré l'échelle, ouverture ou couvercle visible.
- La personne est assise sur le bord supérieur ou sur une saillie crédible :
  bassin en contact réel avec la surface, jambes pendantes ou croisées,
  une main posée sur le produit, l'autre libre ou tenant un accessoire.
- L'assise doit convaincre : ombre de contact sous la personne, pli du
  vêtement au point d'appui, aucune jambe qui traverse le produit.
- Le visage reste le premier point focal : net, éclairé, jamais masqué par
  une éclaboussure, un accessoire ou du texte.
- Éclaboussures et liquide en arc derrière et sous le produit, en
  transparence partielle, avec reflets cohérents avec la lumière principale.
- Accessoires flottants en trois plans : quelques-uns nets au premier plan
  sans couvrir visage ni étiquette, le reste en arrière-plan légèrement flou.
- Fond simple, dégradé ou studio coloré accordé à la palette, sans décor
  concurrent ; une seule source de lumière cinématique, ombres douces.

## Prompt construit par variables

Assembler le prompt dans cet ordre, en remplaçant chaque variable par la
valeur confirmée, sans ajouter d'élément non demandé :

1. Style : scène publicitaire surréaliste hyper-réaliste, photographie
   produit premium, éclairage cinématique, détails nets.
2. Personne : même visage et même identité que la photo de référence,
   tenue choisie, pose assise détendue et confiante, regard vers l'objectif
   sauf demande contraire.
3. Produit géant : type d'objet, couleurs dominantes, étiquette générique
   abstraite ou nom autorisé, surface propre et lisible.
4. Univers de saveur : éclaboussures du liquide ou de la matière, fruit ou
   ingrédient principal flottant avec gouttelettes, éléments secondaires.
5. Composition : produit centré, personne sur le bord supérieur, fond
   simple, espace libre réservé si un texte doit être ajouté ensuite.
6. Interdits : aucun logo tiers, aucun texte inventé, aucun filigrane,
   aucune main déformée, aucun membre supplémentaire, aucun visage altéré.

Exemple de réglage, à adapter et non à copier tel quel : canette générique
violette et jaune, saveur raisin, hoodie violet, éclaboussures de liquide
violet pétillant, poire verte flottante, bonbons colorés et boules de glace
violette. Changer produit, saveur, couleurs et tenue selon la demande.

## Format et résolution

- Annoncer le format avant génération : portrait 9:16 pour story, reel ou
  couverture vidéo ; 4:5 ou carré pour fil social ; paysage seulement si le
  canal l'exige.
- Ne pas promettre une résolution extrême type « 8K » : demander la plus
  grande taille propre que l'outil gratuit retenu fournit réellement, puis
  mesurer les dimensions du fichier livré.
- Si l'image doit servir de base à une vidéo ensuite, composer en 720×1280
  avec marges de sécurité haut et bas, pour un clip image-vers-vidéo de
  5 secondes sans recadrage du visage ni du produit.
- Texte éventuel : court, budgété, lisible à taille téléphone, ajouté de
  préférence après génération dans un éditeur pour garantir l'orthographe ;
  jamais de petit texte généré illisible dans la scène.

## Variantes produit et saveur

- Boisson fruitée : canette ou bouteille générique, éclaboussures du jus,
  fruit principal, glaçons, gouttelettes.
- Glace ou dessert : pot ou cornet géant, boules de glace, coulis, fruit,
  éclats de biscuit ou de chocolat selon la recette réelle.
- Snack salé : paquet générique, ingrédients réels du produit en vol,
  matière croustillante, aucune promesse santé inventée.
- Cosmétique : flacon générique, matière crémeuse ou gel, ingrédient
  végétal réel, lumière douce, aucune allégation médicale.
- Changer une seule variable à la fois entre variantes pour comparer :
  saveur, puis tenue, puis pose, en gardant la même identité.

## Contrôle qualité avant livraison

- Identité : le visage est celui de la photo, sans rajeunissement ni
  transformation en sosie ; coiffure et traits distinctifs préservés.
- Corps : mains complètes avec le bon nombre de doigts, assise crédible,
  jambes et pieds cohérents, tenue sans logo tiers.
- Produit : forme lisible, étiquette générique propre ou nom autorisé
  exact, aucune lettre parasite, aucune marque tierce reconnaissable.
- Accessoires : conformes à la saveur, aucun élément ne masque le visage
  ni l'étiquette, éclaboussures sans traverser la personne.
- Texte : absent ou exact mot pour mot, lisible sur téléphone, sans prix
  ni contact inventé.
- Coins et bords : aucun filigrane dans les quatre coins, aucun élément
  essentiel coupé, marges respectées pour le canal visé.
- Fichier : dimensions mesurées, format annoncé respecté, image nette à
  100 % sur le visage et sur l'étiquette.

## Rejet et régénération ciblée

- Rejeter si le visage a changé, si une main est déformée, si une marque
  tierce est reconnaissable ou si du texte parasite apparaît.
- Corriger un seul défaut par régénération en nommant le défaut précis et
  en gardant toutes les autres variables identiques.
- Après deux échecs sur le même défaut, simplifier la scène : moins
  d'accessoires, pose plus simple, étiquette entièrement abstraite.
- Ne jamais livrer une image rejetée en la présentant comme validée ;
  dire le défaut restant si l'utilisateur veut la garder malgré tout.

## Livraison

- Livrer l'image finale avec un lien direct téléchargeable, ses dimensions
  mesurées et le format, en rappelant les variables utilisées.
- Proposer, sans l'imposer, la suite possible : déclinaison autre saveur,
  version avec titre ajouté proprement, ou clip image-vers-vidéo de
  5 secondes en 720×1280 à partir de cette image de base.
- Ne publier nulle part sans validation explicite de l'image, du texte
  d'accompagnement et du compte de destination.
