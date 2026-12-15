---
name: stock-perissables-seuils-rupture-boutique
description: "Gérer le stock d'une petite boutique en FCFA : seuil d'alerte, rupture annoncée proprement, rotation des périssables et inventaire rapide. Utiliser quand un produit vendu se révèle absent ou périmé. Ne pas utiliser pour le catalogue à variantes logiciel (voir catalogue-produits-variantes-stock) ni la prévision statistique (voir inventory-forecasting)."
---

# Stock simple : seuils, ruptures et produits périssables

## Quand utiliser / Quand ne pas utiliser

Utiliser quand :
- La boutique vend sur WhatsApp ce qui n'est plus en rayon.
- Des produits alimentaires ou cosmétiques approchent leur date limite sans rotation.
- Il faut un seuil de réassort simple, sans logiciel lourd.

Ne pas utiliser pour :
- Structure catalogue et variantes : catalogue-produits-variantes-stock.
- Prévision de demande avancée : inventory-forecasting.
- Caisse point de vente complète : pos-caisse-stock-boutique.

## Principes

- Le stock vendable est le stock physiquement présent, en bon état et non réservé : trois soustractions avant d'annoncer une disponibilité.
- Premier entré, premier sorti pour les périssables ; une date limite proche se traite par promotion honnête ou retrait, jamais par dissimulation.
- Un seuil d'alerte vaut consommation moyenne pendant le délai fournisseur, plus une marge de sécurité modeste.
- Une rupture annoncée tôt avec alternative ou date de retour fidélise plus qu'une promesse floue.

## Procédure

1. Tenir une liste unique par produit : quantité en rayon, réservée, date limite la plus proche, seuil d'alerte, fournisseur et délai habituel.
2. À chaque vente, décrémenter immédiatement ; à chaque réception, contrôler quantité, état et dates avant mise en rayon.
3. Chaque matin, lister les produits sous seuil et ceux à date limite proche ; commander ou promouvoir le jour même.
4. Retirer de la vente tout produit périmé ou douteux, le journaliser en perte, ne jamais le reconditionner en silence.
5. Quand un produit commandé manque : prévenir le client avant préparation, proposer remplacement au même prix ou remboursement de la ligne, au choix du client.
6. Inventaire tournant hebdomadaire sur les 20 produits qui font l'essentiel du chiffre ; écart inexpliqué cherché le jour même.
7. Ne jamais afficher « en stock » un produit dont la quantité réelle est inconnue : vérifier physiquement avant de confirmer une grosse commande.

## Exemple chiffré (FCFA)

Jus en bouteille vendu 1 000 FCFA : 40 en rayon, 6 réservés, seuil d'alerte 15, délai fournisseur 3 jours, consommation environ 8 par jour. Seuil cohérent : 8 fois 3 = 24, donc commander dès 24, pas attendre 15. Lot daté le plus proche placé devant et promu avant échéance si besoin.

## Messages modèles

- « Il nous reste 4 bouteilles du parfum demandé, je vous les réserve jusqu'à 18 h. Les autres parfums sont disponibles en quantité. »
- « Le produit commandé vient de finir. Je peux le remplacer par l'équivalent au même prix, ou vous rembourser cette ligne de 2 000 FCFA. Que préférez-vous ? »

Ces messages sont des gabarits à adapter avec les montants, délais et zones réels du commerçant ; aucun prix ne doit être copié sans validation.

## Erreurs fréquentes

- Compter le stock réservé pour un autre client comme disponible.
- Mélanger les lots sans regarder les dates, puis découvrir la péremption chez le client.
- Commander au feeling sans seuil, en alternant rupture et surstock.

## Critères de succès

- Le client connaît le prix total, le délai et la règle applicable avant de payer ou de se déplacer.
- Chaque décision est traçable : numéro de commande, montant en FCFA, fait daté, personne responsable.
- Les cas limites suivent la règle annoncée à l'avance, sans improvisation au cas par cas.
- Les motifs d'incident sont journalisés et revus chaque semaine pour corriger la cause.

## Registre minimal et revue hebdomadaire

Tenir un registre unique, papier ou tableur, relu chaque semaine par la personne responsable :

- Date et heure de chaque fait important, en heure locale de la boutique.
- Numéro de commande concerné, jamais seulement le prénom du client.
- Montant en FCFA entiers : total, payé, reste, remboursement éventuel.
- Canal utilisé : espèces, MTN MoMo, Moov Money, Celtiis Cash ou agrégateur.
- Référence de transaction vérifiée quand un paiement électronique est en jeu.
- Décision prise et règle annoncée au client qui la justifie.
- Nom de la personne qui a traité le dossier, pour savoir qui relancer.
- Suite attendue et date limite : rappel, remboursement, retrait, réassort.
- Motif d'incident classé en quelques catégories stables, sans texte libre interminable.
- Action corrective décidée quand le même motif revient trois fois dans le mois.

La revue hebdomadaire compare ce registre aux encaissements et aux commandes livrées.
Tout écart inexpliqué est traité avant la semaine suivante, pas accumulé.
Les chiffres revus servent à ajuster les règles affichées aux clients, jamais à les contourner en silence.

## Limites et points à vérifier

- Les règles sanitaires et d'étiquetage des produits périssables au Bénin ne sont pas vérifiées dans cette skill : se renseigner auprès des autorités compétentes avant de vendre des produits sensibles.
- Aucun tarif de commission, frais d'opérateur ou délai de traitement n'est affirmé sans vérification sur le compte ou la documentation officielle en vigueur.
- Aucun compte nouveau, aucun paiement et aucun envoi de masse ne sont autorisés par cette skill sans accord explicite du commerçant.
