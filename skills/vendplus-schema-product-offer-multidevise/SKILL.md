# Schéma Product/Offer VendPlus multi-devises et multi-boutiques

Le schéma doit dire exactement ce que la page et le checkout disent ; un prix structuré faux est pire qu'aucun schéma.

## Quand activer / ne pas activer

Activer quand : « ajouter les données structurées de mon produit », prix FCFA et prix EN sur des boutiques différentes, rich results produit.

Ne pas activer pour : schéma FAQ (vendplus-faq-achat-objections-schema) ou schéma d'organisation (vendplus-schema-organization-sameas).

Skill voisine à préférer selon l'angle : schema-markup-generator. Celle-ci couvre l'angle VendPlus Global (produits digitaux FR/EN, boutiques par pays sur Whop/Chariow/Maketou/Gumroad/Systeme.io, flagship 4 900 FCFA côté FR).

## Règles non négociables

- Prix exacts partout : le prix cité égale le checkout de la boutique du pays ; flagship VendPlus 4 900 FCFA côté FR, devise locale côté EN.
- Aucune promesse de première place, de citation IA, de viralité ou de revenu ; annoncer des actions et des mesures datées.
- Aucun faux engagement : pas de bots, achats de vues/likes/followers, pods, faux avis, fermes de liens ni listes achetées.
- Consentement : messages et relances uniquement aux personnes opt-in, sortie simple et respectée.
- Aucun compte, paiement ou publication sans accord explicite du propriétaire nommant l'action.
- Vidéo éventuelle en 720p, sans filigrane, lisible sans le son ; vérifier durée et fichier avant diffusion.

## Méthode pas à pas

### 1. Champs obligatoires utiles

name, description, image réelle, offers avec price, priceCurrency, availability, url de la boutique du pays.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 2. Devise par boutique

FCFA (XOF) côté FR, devise locale côté EN ; ne jamais convertir au taux inventé.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 3. Avis seulement réels

aggregateRating uniquement si des avis vérifiables existent et sont affichés ; sinon omettre.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 4. Cohérence page/checkout

Prix structuré = prix visible = prix checkout ; revérifier à chaque changement de prix.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 5. Validation

Tester le JSON-LD (outil local ou Rich Results Test), corriger les erreurs avant mise en ligne.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

## Critères de réussite

- Prix et devise identiques page, schéma et checkout
- Aucun avis ni note inventés dans le balisage
- JSON-LD validé sans erreur

## Limites honnêtes

- Le balisage ne garantit ni affichage enrichi ni classement.
- Les plateformes Whop/Gumroad etc. gèrent leur propre balisage : ce skill vise les pages propres.

- Les règles des plateformes et des moteurs changent : re-vérifier la source officielle avant chaque lancement et dater la vérification.
- Les résultats SEO/GEO et d'affiliation se mesurent en semaines ; rapporter les chiffres réels, y compris à zéro.

## Livrable

JSON-LD Product/Offer par produit-boutique + rapport de validation.

## Journal

Consigner date, pays, boutique, action, lien ou URL, résultat mesuré et prochaine décision ; ne jamais réécrire un chiffre passé.

## Entrées à réunir avant de commencer

- Produit concerné, pays et langue visés, boutique officielle du pays (Whop, Chariow, Maketou, Gumroad ou Systeme.io).
- Prix exact affiché au checkout de cette boutique et devise, relevés le jour même.
- Objectif mesurable de l'action et période d'observation, écrits avant de commencer.
- Assets et textes déjà validés à réutiliser, sans créer de variante contradictoire.
- Contraintes connues : règles de la plateforme, budget éventuel, délais de support tenables.

## Erreurs fréquentes à éviter

- Citer un prix, un taux ou un délai de mémoire au lieu de le relire sur la source officielle datée.
- Copier la même page, le même texte ou le même visuel sur tous les pays sans adaptation réelle.
- Conclure sur des clics ou des vues alors que seules les ventes nettes et les réponses mesurées comptent.
- Lancer l'action sans journal : sans date ni URL, aucun résultat n'est comparable ensuite.
