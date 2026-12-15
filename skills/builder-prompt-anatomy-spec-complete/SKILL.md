---
name: builder-prompt-anatomy-spec-complete
description: "Use when: writing the first prompt for an AI app builder (Biela/Lovable/Bolt/v0) and needing a complete specification structure — goal, users, screens, data, rules, integrations, constraints, acceptance tests — instead of a one-line wish. Not for: follow-up fixes (builder-followup-correction-prompts), template remix (builder-template-gallery-remix), or generic prompt engineering theory."
---

# Anatomie d'un prompt builder complet

Un builder dépense des tokens à chaque génération. Un prompt d'une ligne
(« fais une app de boulangerie ») produit un écran générique, puis cinq
prompts de correction pour le ramener au besoin réel. Un prompt complet,
écrit une fois, coûte moins cher et donne un premier jet proche du but —
décisif quand le plan gratuit n'est pas rechargeable.

## Les 10 sections, dans cet ordre
1. **Objectif en une phrase** : qui gagne quoi. « Vendre les produits de la
   boulangerie aux clients de Calavi, commande par WhatsApp. »
2. **Utilisateurs et rôles** : visiteur, client, admin ; ce que chacun voit
   et ne voit jamais (ex. les commandes des autres clients).
3. **Écrans** : liste fermée, avec pour chacun son contenu et son action
   principale. Un écran non listé ne doit pas être inventé.
4. **Données** : entités, champs, exemples réels fournis par le client
   (vrais produits, vrais prix en FCFA). Interdire les données fictives
   présentées comme réelles.
5. **Règles métier** : calculs, seuils, états (commande reçue → préparée →
   livrée), ce qui est impossible et doit être refusé proprement.
6. **Design** : renvoi au Brand Kit (builder-brand-kit-applied) + gabarit
   d'écran : en-tête, navigation, pied de page, états vides.
7. **Intégrations** : base de données, authentification, paiement adapté au
   pays (Mobile Money via SASPay/Flutterwave au Bénin, pas Stripe en direct),
   WhatsApp, e-mail. Nommer le service réel, pas « un système de paiement ».
8. **Contraintes techniques** : mobile d'abord, réseaux lents, images
   légères, 720p pour la vidéo, aucun filigrane, français.
9. **Interdits** : pas de compte obligatoire pour acheter, pas de texte qui
   déborde, pas d'écran sans retour, pas de prix inventés.
10. **Tests d'acceptation** : 5 à 8 vérifications concrètes que l'agent doit
    passer avant de livrer (« je peux commander 2 pains, le total affiche
    le bon montant en FCFA, le bouton WhatsApp contient la commande »).

## Gabarit prêt à copier
```text
Crée {type d'app} pour {activité} à {ville, pays}.
Objectif : {résultat mesurable pour l'utilisateur}.
Utilisateurs : {rôles et droits de chacun}.
Écrans (liste fermée) : 1) {écran : contenu + action principale}
2) ... 3) ...
Données réelles à utiliser telles quelles : {produits/prix/textes}.
N'invente aucune donnée ; si un champ manque, état vide propre.
Règles métier : {calculs, états, refus}.
Design : applique le Brand Kit ci-joint ; mobile d'abord ;
zéro texte qui déborde ; retour visible sur chaque panneau ;
formulaires lisibles ; défilement fluide.
Intégrations : {base/auth/paiement/WhatsApp/e-mail, services nommés}.
Contraintes : français, prix en FCFA, images légères, vidéo 720p,
aucun filigrane, fonctionne sur connexion lente.
Interdits : {liste}.
Avant de livrer, vérifie : {tests d'acceptation numérotés}.
Commence par l'écran {principal} seul, puis attends ma validation
avant les autres écrans.
```

## Dosage
- Trop court : l'agent comble les trous avec ses habitudes (devise dollar,
  anglais, paiement carte) — coûteux à défaire.
- Trop long d'un bloc : demander tout en une génération épuise les tokens et
  mélange les erreurs. Le prompt complet décrit tout, mais la dernière ligne
  limite la première génération à un écran témoin.
- Répéter les contraintes critiques (FCFA, retour partout, zéro débordement)
  dans chaque prompt de suivi : les agents spécialisés ne relisent pas
  toujours tout l'historique.

## Avant d'envoyer
Relire en cherchant : un prix sans devise, un écran sans action principale,
un rôle sans droit d'accès, une intégration sans nom de service, un test
d'acceptation invérifiable (« beau », « moderne »). Corriger ces cinq points
prend deux minutes et économise plusieurs générations.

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
