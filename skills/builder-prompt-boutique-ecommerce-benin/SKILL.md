---
name: builder-prompt-boutique-ecommerce-benin
description: "Use when: prompting an AI app builder to create an online shop for a Beninese/West-African seller — FCFA catalogue, cart, WhatsApp ordering, Mobile Money payment (SASPay/Flutterwave), delivery zones. Not for: Shopify store operations (shopify), marketplace listings, or a full custom e-commerce codebase."
---

# Prompt builder — boutique en ligne au Bénin

Le builder par défaut génère une boutique américaine : dollars, carte
bancaire, livraison « 3-5 business days », compte obligatoire. Au Bénin, la
vente réelle passe par FCFA, WhatsApp, Mobile Money (MTN, Moov, Celtiis) et
la livraison négociée par quartier. Le prompt doit imposer ces réalités dès
la première génération, sinon chaque écran est à refaire.

## Décisions à prendre avant le prompt
- **Canal de commande** : panier + bouton WhatsApp (message pré-rempli avec
  articles, quantités, total, nom, quartier) et/ou paiement Mobile Money
  intégré. Les deux peuvent coexister : payer maintenant ou commander sur
  WhatsApp et payer à la livraison.
- **Catalogue réel** : noms, prix en FCFA, photos réelles des produits.
  Jamais de produits inventés ni de prix « à partir de » non validés.
- **Zones et frais de livraison** : liste fermée (ex. Calavi, Cotonou,
  Lokossa) avec frais par zone, ou « frais confirmés sur WhatsApp » si le
  client ne veut pas figer de tarifs.
- **Stock** : affiché ou non ; produit épuisé = badge « Épuisé » et bouton
  désactivé, pas de suppression silencieuse.
- **Admin caché** : accès protégé pour modifier produits et prix, jamais
  visible dans la navigation publique ; les commandes d'un client ne sont
  jamais visibles par un autre.

## Gabarit prêt à copier
```text
Crée une boutique en ligne mobile d'abord pour {activité} à {ville},
Bénin. Objectif : le client voit les produits, compose son panier et
commande en moins d'une minute, sans créer de compte.
Écrans : 1) Accueil : en-tête logo + numéro WhatsApp visible dès le
premier écran, produits en grille, recherche, catégories.
2) Fiche produit : photo entière non rognée, prix en FCFA, description
complète sans troncature, quantité, bouton Ajouter, retour visible.
3) Panier : lignes modifiables, sous-total, zone de livraison au choix
({zones et frais}), total en FCFA.
4) Commande : nom, téléphone, quartier, puis deux actions :
« Commander sur WhatsApp » (message pré-rempli avec le détail et le
total) et « Payer par Mobile Money » ({SASPay/Flutterwave}).
5) Confirmation : récapitulatif, numéro de commande, retour à l'accueil.
Catalogue réel à utiliser tel quel : {produits, prix FCFA, photos}.
N'invente aucun produit, prix, avis ni promotion.
Design : Brand Kit ci-joint ; prix toujours en FCFA formatés
(15 000 F) ; zéro texte qui déborde ; retour sur chaque panneau ;
formulaires lisibles y compris autofill ; images légères, chargement
paresseux ; français.
Interdits : dollars/euros, paiement par carte comme seul moyen,
compte obligatoire, avis clients inventés, compte à rebours fictif.
Vérifie avant de livrer : ajout de 2 produits, total exact en FCFA,
message WhatsApp complet, produit épuisé non commandable, aucun
débordement sur 360px.
Commence par l'accueil + fiche produit, puis attends ma validation.
```

## Paiement : la vérité locale
Stripe ne prend pas le Bénin en direct pour un marchand local ; les voies
réelles sont SASPay ou Flutterwave (Mobile Money MTN/Moov/Celtiis), ou le
paiement à la livraison confirmé sur WhatsApp. Si le builder propose Stripe
par défaut, le prompt de correction doit le remplacer nommément, et la
vérification du paiement doit se faire côté serveur (webhook/retour signé),
jamais sur la seule page de remerciement. Voir
builder-integrations-supabase-github-paiement-benin.

## Confiance sans faux signaux
Afficher le vrai numéro WhatsApp, la vraie ville, les vrais horaires. Pas de
« 2 000 clients satisfaits » inventé, pas de fausses étoiles. Une photo
réelle du produit vaut mieux qu'une image générée qui ne correspond pas à
ce qui sera livré.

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
