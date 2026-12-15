---
name: builder-integrations-supabase-github-paiement-benin
description: "Use when: wiring an AI-builder app to real services — Supabase database/auth with row-level security, GitHub import/export, and Benin payment via SASPay/Flutterwave Mobile Money instead of default Stripe. Not for: Supabase internals deep-dives (supabase-rls-policies), Flutterwave API reference (flutterwave-integration), or handling raw secret keys in chat."
---

# Intégrations d'un builder : Supabase, GitHub, paiement local

Une app de builder sans intégrations est une maquette : données perdues au
rechargement, aucun compte réel, paiement décoratif. Trois branchements
changent tout, et chacun a un piège classique à désamorcer dans le prompt.

## Supabase : base et authentification
- Exiger de vraies tables (produits, commandes, contacts) plutôt que des
  données codées dans l'interface ; tester en créant, rechargeant, puis en
  ouvrant avec un second compte.
- **Sécurité par ligne (RLS)** : chaque utilisateur ne lit/écrit que ses
  données ; l'admin passe par un rôle séparé. Une clé publique dans le
  navigateur n'est sûre qu'avec des règles RLS correctes ; la clé de service
  ne doit jamais apparaître côté client ni dans le code exporté partagé.
- Auth : e-mail + mot de passe, vérification, mot de passe oublié ; décider
  ce qui est public (catalogue) et ce qui exige un compte (commandes, CRM).
- Sauvegarde/export : prévoir l'export des données (CSV/SQL) dès le départ ;
  les données du client ne doivent pas être otages du builder.

## GitHub : importer, exporter, versionner
- Importer un dépôt/branche existant comme point de départ quand le builder
  le propose, plutôt que repartir de zéro.
- Exporter/pousser le code généré vers un dépôt appartenant à l'utilisateur
  après chaque étape validée : c'est l'assurance vie si le compte builder
  ferme, si les tokens s'épuisent ou si le projet passe en code propre.
- Commits lisibles par étape (« accueil validé », « paiement Mobile Money »)
  pour pouvoir revenir en arrière après un prompt de correction raté.
- Ne jamais committer de secret : clés d'API et mots de passe vivent dans
  les variables d'environnement du service d'hébergement, pas dans le dépôt.

## Paiement au Bénin : remplacer le défaut Stripe
Les builders proposent Stripe par défaut ; un marchand béninois ne peut pas
l'utiliser en direct pour encaisser localement. Voies réelles :
- **SASPay** : checkout Mobile Money (MTN, Moov, Celtiis), sessions de
  paiement et vérification ; déjà éprouvé pour le concours d'éloquence
  (1 100 FCFA d'inscription).
- **Flutterwave** : Mobile Money et cartes selon pays, webhooks de
  confirmation.
- **WhatsApp + paiement à la livraison** : souvent le meilleur premier pas
  pour une petite boutique ; le paiement intégré vient ensuite.
Règles dures à écrire dans le prompt : montant calculé côté serveur (jamais
le prix envoyé par le navigateur), confirmation uniquement sur webhook ou
vérification serveur signée, états de commande (en attente, payée, échouée,
remboursée), reçu/récapitulatif pour le client, aucun numéro Mobile Money
stocké dans l'app.

## Prompt d'intégration prêt à copier
```text
Branche l'app sur de vrais services, sans changer les écrans validés.
Base/auth : Supabase, tables {liste}, authentification e-mail,
règles d'accès par utilisateur activées : un compte ne voit que ses
données ; {catalogue} reste public en lecture. Aucune clé secrète
côté navigateur.
Paiement : remplace tout paiement carte/Stripe par Mobile Money via
{SASPay/Flutterwave}, montants en FCFA calculés côté serveur,
confirmation par vérification serveur uniquement, états de commande
en attente/payée/échouée, récapitulatif client après paiement.
WhatsApp : bouton de commande/contact {numéro} avec message pré-rempli.
GitHub : prépare l'export du code vers mon dépôt après validation.
Vérifie : deux comptes ne voient pas leurs données respectives ;
un paiement test aboutit et la commande passe en payée ; un montant
modifié côté navigateur est refusé.
```

## Honnêteté des comptes
Créer les comptes Supabase/GitHub/SASPay appartient à l'utilisateur ; ne
jamais demander ni coller de clé secrète dans le chat ou dans un prompt de
builder. Le prompt décrit le branchement, les identifiants se saisissent
dans les réglages du service concerné.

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
