---
name: builder-prompt-[boulangerie]-exemple
description: "Use when: building or prototyping the [boulangerie] bakery shop/landing in an AI builder — verified catalogue in FCFA, WhatsApp ordering, Calavi and Lokossa (Agnivèdji), premium fluid design rules. Not for: publishing [boulangerie] on social networks without explicit agreement, inventing products/prices, or replacing the production site without validation."
---

# Exemple complet — [boulangerie] dans un builder

Exemple d'application des skills builder-* à un cas réel : [boulangerie],
boulangerie vendant à Calavi et Lokossa (Agnivèdji), commande par WhatsApp,
prix en FCFA. Le site de production vit en code propre ; ce prompt sert à
prototyper une variante, une page campagne ou à tester un builder — avec
les mêmes exigences que la production.

## Faits vérifiés à ne jamais déformer
- Catalogue et prix exacts fournis par l'utilisateur au moment du prompt ;
  ne jamais inventer un produit, un prix ou une promotion. Si le catalogue
  n'est pas joint au prompt, s'arrêter et le demander.
- Zones : Calavi et Lokossa (Agnivèdji) — pas « Cotonou uniquement ».
- Numéro WhatsApp et canal WhatsApp visibles dès le premier écran, dans
  l'en-tête.
- Salade présentée dans une boîte blanche (photo réelle), produits montrés
  entiers, jamais rognés.
- Admin caché, panier et commandes privés : un client ne voit jamais les
  commandes d'un autre.
- Aucune publication sur les réseaux sociaux de [boulangerie] sans accord
  explicite nouveau ; le prototype builder ne publie rien.

## Prompt complet prêt à adapter
```text
Crée une boutique en ligne mobile d'abord pour [boulangerie],
boulangerie à Calavi et Lokossa (Agnivèdji), Bénin.
Objectif : le client voit les produits, compose son panier et
commande sur WhatsApp en moins d'une minute, sans compte.
Premier écran : logo, numéro WhatsApp et canal WhatsApp dans
l'en-tête, produits phares en grille, prix en FCFA.
Écrans : 1) Accueil catalogue par catégories, recherche.
2) Fiche produit : photo entière non rognée, description complète
sans troncature, prix FCFA, quantité, ajouter au panier, retour.
3) Panier : lignes modifiables, total FCFA, choix de zone
(Calavi / Lokossa Agnivèdji) et mode de récupération.
4) Commande : nom, téléphone, quartier, bouton « Commander sur
WhatsApp » avec message pré-rempli (articles, quantités, total,
zone) ; paiement Mobile Money à la confirmation si activé.
5) Confirmation : récapitulatif, retour accueil.
Catalogue réel joint à ce prompt : utiliser noms, prix et photos
tels quels ; n'inventer aucun produit, prix, avis ni promotion.
Design premium et fluide : Brand Kit joint, défilement sans
saccade, images légères en chargement paresseux (aucune vidéo qui
démarre toute seule), zéro texte qui déborde sur téléphone,
tablette et ordinateur, retour visible sur chaque panneau,
texte des formulaires lisible y compris autofill, français,
prix formatés en FCFA (ex. 500 F, 15 000 F), aucun filigrane.
Interdits : dollars/euros, compte obligatoire, avis inventés,
admin visible dans la navigation, commandes d'autres clients
visibles, descriptions tronquées.
Vérifie : commande de 2 produits avec total exact, message WhatsApp
complet, aucun débordement à 360px, retour depuis chaque panneau,
premier écran qui vend sans défilement sur mobile.
Commence par Accueil + Fiche produit, puis attends ma validation.
```

## Ce que cet exemple enseigne
Chaque ligne répond à une correction réelle déjà vécue : débordements,
formulaires illisibles, panneaux sans retour, descriptions tronquées,
lenteur. Un prompt d'exemple n'est pas un texte à réciter : c'est la mémoire
des défauts à interdire dès la première génération. Pour un autre client,
garder la structure, remplacer les faits vérifiés par les siens.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
