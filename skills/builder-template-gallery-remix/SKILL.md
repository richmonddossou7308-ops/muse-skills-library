---
name: builder-template-gallery-remix
description: "Use when: choosing a template from an AI app builder gallery and remixing it — auditing structure, replacing content/brand/data, checking licence and hidden demo content before building on it. Not for: copying a proprietary prompt library, website cloning of third-party brands, or scaffolding code templates (app-builder)."
---

# Galerie de templates et remix dans un builder

Partir d'un template fait gagner des tokens et du temps, à condition de le
remixer méthodiquement. Le risque : hériter d'une structure pensée pour un
autre pays (dollars, carte bancaire, anglais), de données de démonstration
oubliées dans un coin, et d'un design que tout le monde reconnaît.

## Choisir : grille d'audit en 10 minutes
- **Structure** : les écrans du template correspondent-ils à la liste fermée
  du projet ? Un écran en trop se supprime, un écran manquant coûte une
  génération complète.
- **Données** : le template a-t-il une vraie base/auth, ou seulement des
  données codées en dur dans l'interface ? Vérifier en créant un élément,
  en rechargeant la page, puis en se connectant avec un autre compte.
- **Paiement et devise** : Stripe/dollars par défaut = remplacement à
  prévoir (FCFA, Mobile Money SASPay/Flutterwave, WhatsApp).
- **Responsive** : ouvrir l'aperçu en 360 px ; débordements et boutons
  coupés dans le template se retrouveront dans le produit.
- **Licence et origine** : template fourni par le builder pour ses
  utilisateurs, ou copie d'un site tiers ? Ne jamais remixer l'identité
  d'une marque tierce (logo, photos, textes) ; la structure et les idées
  de mise en page sont le terrain légitime du remix.
- **Poids** : images/vidéos de démonstration lourdes à remplacer par des
  médias légers (720p, chargement paresseux).

## Remix : ordre des remplacements
1. **Brand Kit d'abord** : couleurs, polices, logo, ton — tout l'écran
   change d'identité en une génération au lieu de retouches éparses.
2. **Contenu réel** : textes, produits, prix en FCFA, photos du client.
   Traquer les restes : noms de démonstration, avis fictifs, adresses
   étrangères, mentions légales d'exemple, liens morts.
3. **Règles métier** : zones de livraison, étapes de pipeline, créneaux —
   adapter aux réalités locales du projet.
4. **Intégrations** : base, auth, paiement local, WhatsApp ; retirer les
   intégrations inutiles du template (elles consomment et exposent).
5. **Nettoyage** : supprimer écrans, images et code de démonstration ;
   vérifier qu'aucune donnée fictive n'est présentée comme réelle.

## Prompt de remix prêt à copier
```text
Remixe ce template pour {activité} à {ville}, Bénin, sans changer
sa structure d'écrans sauf : {ajouts/suppressions}.
1) Applique le Brand Kit ci-joint partout (couleurs, polices, logo
fourni, ton français).
2) Remplace tout le contenu de démonstration par le contenu réel
fourni : {textes, produits, prix en FCFA, photos}. Supprime avis,
chiffres et clients fictifs ; aucun reste de démo ne doit subsister.
3) Adapte au contexte local : prix en FCFA formatés (15 000 F),
commande WhatsApp {numéro}, paiement Mobile Money
{SASPay/Flutterwave} à la place de la carte, ville et zones {zones}.
4) Corrige : zéro texte qui déborde sur 360px, retour visible sur
chaque panneau, formulaires lisibles, images légères 720p max.
Ne touche pas à : {éléments validés}. Liste à la fin ce que tu as
remplacé, supprimé et laissé inchangé.
```

## Quand abandonner le template
Si plus de la moitié des écrans doit être refaite, si les données sont
codées en dur sans base, ou si le paiement/auth sont absents et centraux
pour le projet, repartir d'un prompt complet (builder-prompt-anatomy-spec-
complete) coûte moins cher que de réparer le template génération après
génération.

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
