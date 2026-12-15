---
name: recherche-filtres-catalogue-mobile
description: "Ajouter recherche et filtres utiles à un catalogue boutique mobile sans usine à gaz. Use when: « on ne trouve rien dans le catalogue », filtres prix/catégorie, recherche produit boutique. Not for: moteur de recherche d'entreprise (elasticsearch-search-relevance), SEO (seo-page-produit-contenu-francophone), catalogue de moins de 12 produits (inutile)."
---
# Recherche et filtres catalogue mobile (petit catalogue FCFA)

## Quand c'est utile, quand ça ne l'est pas
- Moins de 12 produits : catégories et ordre suffisent, la recherche ajoute du bruit.
- Dès 30 produits ou plusieurs familles, recherche + 2 à 4 filtres font gagner des ventes.
- Le filtre doit répondre aux questions réelles des clients WhatsApp, pas aux champs de la base.

## Recherche tolérante
- Chercher dans nom, catégorie, synonymes locaux et fautes fréquentes (sans accents, variantes d'orthographe).
- Résultats dès la frappe, produits disponibles d'abord, prix visible sur chaque résultat.
- Zéro résultat : proposer les catégories proches et le bouton WhatsApp « Demander ce produit », jamais une page morte.
- Enregistrer les recherches sans résultat : c'est la liste des produits à ajouter ou renommer.

## Filtres qui servent
- Catégorie, fourchette de prix FCFA réelle du catalogue, disponibilité, occasion/format selon le métier.
- Tissus : couleur/motif, type (Kanvo/Indigo), prix au pagne. Boissons : avec/sans alcool, format, pack ou unité.
- Filtres en pastilles tactiles, état visible, réinitialisation en un tap, compteur de résultats.
- Le filtre ne doit jamais cacher le prix ni exiger de compte.

## Mobile et performance
- Barre de recherche accessible depuis l'accueil et le catalogue, clavier adapté, pas de zoom forcé.
- Filtrage instantané côté client pour un petit catalogue ; pas d'appel serveur à chaque tap sur réseau faible.
- L'état des filtres survit au retour arrière : le client ne recommence pas sa recherche.

## Critères de succès
- Un produit connu se trouve en moins de 10 secondes, testé avec un utilisateur naïf.
- Les recherches sans résultat sont revues chaque mois et traitées (synonyme, renommage, ajout produit).

## Limites honnêtes
- Recherche et filtres ne corrigent ni des noms de produits incompréhensibles ni des photos absentes.
- Ne pas acheter un moteur de recherche payant pour un catalogue de quelques dizaines de produits.

## Quand utiliser / quand ne pas utiliser
- Utiliser dès que la demande touche directement le périmètre décrit dans la description de cette skill.
- Utiliser aussi en relecture d'un existant : appliquer la checklist point par point et noter les écarts.
- Ne pas utiliser pour un sujet voisin déjà couvert par une skill dédiée : suivre le renvoi « Not for » de la description.
- Ne pas utiliser pour inventer prix, stock, avis, délais ou résultats : ces données viennent du commerçant.
- En cas de doute entre deux skills, choisir celle dont le déclencheur correspond au livrable demandé, pas au contexte général.

## Erreurs fréquentes à éviter
- Copier une boutique étrangère (carte bancaire, livraison 24 h partout) sans adapter au paiement et à la logistique du Bénin.
- Afficher un prix attractif puis ajouter des frais découverts au dernier moment : la confiance et la commande tombent ensemble.
- Optimiser le design avant de vérifier prix, stock, photos réelles et délai de réponse WhatsApp.
- Lancer un changement sans mesure avant : impossible ensuite de savoir s'il a aidé ou nui.
- Promettre au commerçant un résultat chiffré (ventes, première place Google) qu'aucune skill ne peut garantir.
- Oublier le téléphone bas de gamme : tester aussi sur petit écran, réseau faible et forte luminosité.

## Procédure de mise en œuvre
- 1. Recueillir les faits réels : produits, prix FCFA, stock, zones et frais de livraison, horaires, paiement accepté.
- 2. Photographier ou vérifier les photos réelles ; écarter toute image qui ne montre pas le produit vendu.
- 3. Appliquer la méthode de cette skill sur un premier périmètre limité (une catégorie, un produit phare).
- 4. Tester le parcours complet comme un client : trouver, choisir, commander, recevoir la confirmation.
- 5. Mesurer avant/après sur une période comparable et décider de généraliser, ajuster ou revenir en arrière.
- 6. Noter ce qui a été changé et quand, pour ne pas refaire ni défaire sans raison.

## Vérification finale avant livraison
- Tous les prix affichés correspondent au tarif réel du commerçant, vérifiés un par un.
- Aucun avis, stock, délai, prix barré ou résultat n'est inventé ou exagéré.
- Le parcours fonctionne sur 320, 360 et 390 px sans débordement ni texte coupé.
- Le bouton WhatsApp ouvre une conversation avec le bon numéro et un message compréhensible.
- Les informations de livraison et de paiement sont identiques sur tous les canaux (site, catalogue, réseaux).
- Le commerçant sait quoi mettre à jour lui-même et à quelle fréquence.
