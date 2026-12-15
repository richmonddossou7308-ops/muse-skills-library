---
name: accueil-boutique-mobile-conversion-benin
description: "Concevoir la page d'accueil d'une boutique FCFA mobile-first qui vend dès le premier écran sur Android bas de gamme. Use when: « ma page d'accueil ne vend pas », refonte accueil boutique WhatsApp, premier écran [boulangerie]/ClientPlus. Not for: fiche produit (fiche-produit-qui-convertit-fcfa), audit complet (audit-conversion-boutique-checklist-mesurable), landing pub payante (ads-landing)."
---
# Accueil boutique mobile qui vend dès le premier écran (Bénin)

## Principe directeur
- Le premier écran (environ 360x640 CSS px, le bas de gamme réel) doit répondre en 3 secondes : quoi, pour qui, combien, comment commander.
- Si le visiteur doit scroller pour voir un prix ou un bouton WhatsApp, l'accueil est une affiche, pas une boutique.
- Budget performance : page utile sous 3 s en 4G faible, images WebP 20-60 Ko, aucun carrousel auto qui pousse le contenu.

## Anatomie du premier écran (ordre strict)
- 1. Barre fine : nom boutique + ville (Calavi / Lokossa) + bouton WhatsApp visible sans scroll.
- 2. Titre bénéfice concret, pas slogan : « Cocktails frais livrés à Calavi, dès [prix réel] F » — prix jamais inventé.
- 3. Photo réelle du produit phare (pas banque d'images), recadrée 4:5, produit entier visible.
- 4. Prix d'appel réel + mention paiement : « Paiement à la livraison ou Mobile Money ».
- 5. CTA unique : « Commander sur WhatsApp » (un seul bouton primaire par écran).
- 6. Preuve courte sous le CTA : note réelle, nombre de commandes réelles, ou rien si non vérifiable.

## Blocs suivants, dans l'ordre de décision
- Catégories en pastilles tactiles (min 44 px) avant le catalogue complet.
- Best-sellers réels (ventes constatées), 4 à 6 produits avec prix FCFA visibles sur la carte.
- Pack / offre du moment avec économie chiffrée honnête (voir prix-promos-packs-seuils-livraison-fcfa).
- Comment ça marche en 3 étapes : choisir, commander WhatsApp, payer à la livraison/Mobile Money.
- Zones et frais de livraison réels, horaires réels, FAQ courte (délai, paiement, retour).

## Règles mobile bas de gamme
- Tester sur 320, 360 et 390 px : zéro débordement horizontal, texte jamais coupé.
- Police système ou une seule famille chargée ; titres lisibles en plein soleil (contraste fort).
- Bouton WhatsApp flottant seulement s'il ne masque ni prix ni CTA ; sinon barre basse fixe.
- Chargement paresseux sous la ligne de flottaison ; le héros est préchargé.
- Aucune vidéo en lecture auto sur l'accueil : elle consomme les données du client.

## Exemple chiffré (structure, prix à remplacer par les réels)
- Héros : photo pack 4 cocktails, « Pack Découverte — [X] F au lieu de [Y] F » si Y est le vrai prix habituel.
- Carte produit : nom, contenance (33 cl), prix unitaire, bouton + ; le total panier reste visible.
- Seuil : « Livraison offerte dès [seuil réel] F à Calavi » seulement si la marge le permet (calcul dans la skill prix/promos).

## Critères de succès mesurables
- Un testeur naïf trouve prix + bouton commande en moins de 5 secondes, sans aide.
- Taux de tap CTA WhatsApp / sessions mobile suivi avant-après, à trafic comparable.
- Aucun débordement 320-1440 px, aucune erreur console, LCP mobile mesuré et noté.
- Chaque prix affiché correspond au catalogue réel du commerçant, vérifié ligne à ligne.

## Limites honnêtes
- Un bel accueil ne compense ni prix hors marché, ni rupture, ni livraison lente : le dire au commerçant.
- Sans trafic, aucune conversion à optimiser : d'abord la visibilité (réseaux, fiche Google, annuaires).
- Ne jamais afficher de compte à rebours, de stock ou d'avis fictifs pour « pousser » à l'achat.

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
