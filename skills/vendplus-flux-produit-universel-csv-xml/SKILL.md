# Flux produit universel VendPlus CSV/XML

Un seul catalogue source, plusieurs exports : c'est ce qui empêche le prix de 4 900 FCFA de devenir trois prix différents selon la plateforme.

## Quand activer / ne pas activer
Activer quand : créer/mettre à jour un flux produit, nouveau pays/produit, divergence de prix détectée.
Ne pas activer pour : schema JSON-LD de page (skill dédiée), llms.txt, sitemap.

## Catalogue canonique (A)
Champs minimaux par produit et par marché : id stable, titre FR, titre EN, description courte honnête, prix, devise ISO, disponibilité, URL canonique hub, URL checkout du pays, image réelle, marque VendPlus Global, catégorie, livraison numérique oui/non, remboursement, langue, pays cible, date de mise à jour.
- Une ligne par marché : ne jamais convertir un prix à la volée dans un export.
- Le checkout de la boutique du pays fait foi ; tout écart bloque l'export.

## Exports
1. ChatGPT Business Hub : CSV selon spécification développeur OpenAI du jour, URL hébergée directe pour import automatique.
2. Google Merchant Center : flux XML/texte, shipping 0 pour immatériel si requis, identifier_exists exact.
3. Microsoft Merchant Center : même base, import Google possible, attributs UCP seulement s'ils sont vrais et documentés.
4. Validation avant envoi : prix=checkout, image accessible, URL 200, devise du pays, aucun champ obligatoire vide, aucun GTIN inventé.
5. Journal : date, export, nombre de produits, erreurs, produits approuvés/refusés par plateforme.

## Rythme C
- Régénérer à chaque changement de prix/produit/URL ; contrôle mensuel d'échantillon flagship FR/EN sur chaque plateforme.
- Archiver l'export précédent pour retour arrière.

## Limites honnêtes
- Gratuit, aucun compte pour générer ; comptes requis seulement pour soumettre.
- Un flux propre ne garantit ni approbation Merchant Center, ni recommandation ChatGPT/Copilot/Gemini.
- Impact moyen (levier commun), effort initial moyen puis faible.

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
