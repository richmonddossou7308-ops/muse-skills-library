# Politique robots.txt pour les crawlers IA de VendPlus

Bloquer un crawler d'entraînement et bloquer un crawler de recherche IA sont deux décisions différentes : les séparer explicitement.

## Quand activer / ne pas activer

Activer quand : « faut-il bloquer GPTBot / ClaudeBot », site propre VendPlus, protéger les pages d'accès produit.

Ne pas activer pour : robots.txt technique général (technical-seo-nextjs-metadata-sitemap-robots) ou llms.txt (vendplus-llms-txt-boutiques-multilingues).

Skill voisine à préférer selon l'angle : seo-geo. Celle-ci couvre l'angle VendPlus Global (produits digitaux FR/EN, boutiques par pays sur Whop/Chariow/Maketou/Gumroad/Systeme.io, flagship 4 900 FCFA côté FR).

## Règles non négociables

- Prix exacts partout : le prix cité égale le checkout de la boutique du pays ; flagship VendPlus 4 900 FCFA côté FR, devise locale côté EN.
- Aucune promesse de première place, de citation IA, de viralité ou de revenu ; annoncer des actions et des mesures datées.
- Aucun faux engagement : pas de bots, achats de vues/likes/followers, pods, faux avis, fermes de liens ni listes achetées.
- Consentement : messages et relances uniquement aux personnes opt-in, sortie simple et respectée.
- Aucun compte, paiement ou publication sans accord explicite du propriétaire nommant l'action.
- Vidéo éventuelle en 720p, sans filigrane, lisible sans le son ; vérifier durée et fichier avant diffusion.

## Méthode pas à pas

### 1. Inventaire des agents

Lister les user-agents IA connus par usage : entraînement, index de recherche IA, navigation d'agent ; vérifier les noms officiels datés.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 2. Décision par usage

Autoriser ce qui peut citer les fiches publiques ; bloquer l'accès aux zones privées pour tous.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 3. Règles d'abord spécifiques

Groupes par user-agent avant la règle générale ; sitemap déclaré ; aucun blocage accidentel des fiches.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 4. Test local

Valider la syntaxe et simuler l'accès de chaque agent aux URLs clés avant mise en ligne.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

### 5. Revue datée

Les agents et leurs noms évoluent : revue trimestrielle notée avec date.

Vérifier avant l'étape suivante : fait daté, source notée, lien testé sur mobile quand il y en a un, prix comparé au checkout.

## Critères de réussite

- Fiches publiques accessibles aux crawlers de recherche choisis
- Zones privées et checkout protégés pour tous les agents
- Syntaxe validée et accès simulés avant publication

## Limites honnêtes

- robots.txt est une consigne, pas une protection technique : les pages sensibles exigent une vraie authentification.
- Bloquer l'entraînement ne bloque pas forcément les citations, et inversement.

- Les règles des plateformes et des moteurs changent : re-vérifier la source officielle avant chaque lancement et dater la vérification.
- Les résultats SEO/GEO et d'affiliation se mesurent en semaines ; rapporter les chiffres réels, y compris à zéro.

## Livrable

robots.txt commenté + tableau de décision par agent IA.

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
