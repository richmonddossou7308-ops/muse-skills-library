# Brave Search : soumission re-fetch VendPlus

Brave a son propre index et crawler, sans webmaster console ni soumission de sitemap documentées. Son formulaire submit-url demande un re-fetch d'URL ; la découverte passe aussi par le Web Discovery Project (opt-in des utilisateurs du navigateur Brave).

## Quand activer / ne pas activer
Activer quand : page hub absente ou périmée dans Brave, prix flagship modifié, contrôle site: Brave.
Ne pas activer pour : Bing/IndexNow (skill dédiée), publicité Brave Ads payante.

## Conditions techniques d'abord (A, Muse seul)
1. Page crawlable par Googlebot : Brave indique ne pas crawler ce que Googlebot ne peut pas crawler ; robots.txt ne sert pas à désindexer chez Brave, utiliser noindex puis re-fetch pour retirer.
2. Réponse rapide et légère, HTML serveur lisible sans JS obligatoire, canonique propre, liens internes depuis l'accueil.
3. Contrôle site:domaine sur search.brave.com, noter les manquantes (accueil, flagship FR, flagship EN, pages pays prioritaires seulement).

## Soumission (A si accès navigateur délégué, sinon B ponctuel)
1. Soumettre une URL canonique à la fois via le formulaire officiel Brave submit-url ; pas de rafale, pas d'URLs de checkout tierces.
2. Journaliser date/URL/réponse ; revérifier site: à J+3 et J+14.
3. Après correction importante (prix, titre), re-soumettre la seule URL changée.
4. Ne jamais simuler des visites Brave/WDP : seuls de vrais utilisateurs opt-in comptent.

## Limites honnêtes
- Gratuit, aucun compte requis pour le formulaire ; FR/EN acceptés, Bénin sans objet.
- Le re-fetch ne garantit ni indexation ni délai ni rang ; audience Brave modeste mais index indépendant utile aussi comme source de certains assistants IA.
- Impact faible-moyen, effort très faible : à faire une fois par page pilier, pas en routine.

## Règles non négociables
- Prix exacts : le prix du flux/fiche égale le checkout de la boutique du pays ; flagship VendPlus 4 900 FCFA côté FR, devise locale réelle côté EN, jamais de conversion inventée.
- Aucune promesse de première place, de citation IA, de recommandation shopping, de viralité ou de revenu : annoncer des actions, des dates et des mesures.
- Aucun faux engagement, faux avis, fausse adresse US/FR, faux numéro, ni contournement d'éligibilité géographique ou d'identité.
- Aucun compte, paiement, publication ou vérification d'identité sans accord explicite du propriétaire nommant l'action ; les codes et pièces d'identité restent son geste, jamais en chat.
- Produit digital dit comme tel : livraison numérique, aucun envoi physique, politique de remboursement réelle et visible.
- Journal daté de chaque soumission : plateforme, URL, compte, statut, preuve, prochaine relance.

## Checklist d'exécution
- [ ] Source officielle relue le jour même, URL et date notées au journal.
- [ ] Éligibilité pays/langue/devise confirmée, pas supposée.
- [ ] Domaine propre et URL canonique vérifiés en 200.
- [ ] Prix du flagship comparé au checkout réel du pays.
- [ ] Titre FR relu, sans promesse de revenu ni de rang.
- [ ] Titre EN relu, sans promesse de revenu ni de rang.
- [ ] Description : contenu réel du kit, format, livraison numérique.
- [ ] Image réelle du produit, accessible publiquement.
- [ ] Politique de remboursement réelle et visible.
- [ ] Contact/support réel et visible.
- [ ] Aucun avis, note ou compteur inventé.
- [ ] Aucune adresse, aucun numéro, aucun identifiant inventé.
- [ ] Compte créé/connecté par l'utilisateur si requis (B).
- [ ] Code de vérification saisi par l'utilisateur seul (B).
- [ ] Pièce d'identité transmise par l'utilisateur seul si exigée (B).
- [ ] Soumission unique, pas de doublon de profil ou de fiche.
- [ ] Capture ou référence de statut archivée au journal.
- [ ] Date de revérification fixée (J+3 puis J+14).
- [ ] Résultat mesuré : présent/absent, approuvé/refusé, clics si fournis.
- [ ] Refus analysé avant toute resoumission.
- [ ] Mise à jour planifiée à chaque changement de prix (C).
- [ ] Revue trimestrielle des règles de la plateforme (C).

## Livrable attendu
Un journal daté par plateforme : action, URL, statut, preuve,
prochaine étape et responsable (A Muse, B utilisateur, C récurrent).
Le rapport distingue toujours fait, en attente et impossible,
sans présenter une soumission comme une visibilité obtenue.
