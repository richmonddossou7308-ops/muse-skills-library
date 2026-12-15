# ChatGPT Business Hub et flux produit VendPlus

Angle nouveau vague 2 (15 déc 2026) : OpenAI documente Business Hub pour e-commerce/online services, y compris hors US quand ChatGPT et la vérification requise sont disponibles ; aucun compte Ads ni Enterprise exigé pour revendiquer un business éligible. Source officielle : https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt

## Quand activer / ne pas activer
Activer quand : « mettre VendPlus dans ChatGPT », « ChatGPT shopping », préparer le flux produit ChatGPT.
Ne pas activer pour : GEO/citations générales (vendplus-citations-ia-preuves-primaires), schema Product (vendplus-schema-product-offer-multidevise), pubs ChatGPT payantes.

## Classification A/B/C
- A (Muse seul) : préparer textes FR/EN, CSV, checklist, journal, tests de questions témoins.
- B (geste unique utilisateur) : connexion à son compte ChatGPT, choix du profil, code téléphone/email, vérification Persona (pièce d'identité, nom légal, enregistrement) — jamais déléguer ni partager les codes.
- C (récurrent) : mise à jour du flux hébergé à chaque prix/produit, lecture Insights mentions/clics 7/28 jours.

## Méthode
1. Prérequis : un site hub sous domaine propre (les URLs produit du flux doivent partager le hostname du profil ; Whop/Chariow/Gumroad en sous-domaine tiers risquent le rejet de lien). Vérifier nom client connu, orthographe exacte avant revendication (après, seule la casse se corrige).
2. L'utilisateur ouvre Business Hub dans ChatGPT web, cherche « VendPlus Global », revendique le profil existant ou ajoute le business en ligne si l'option est offerte ; ne pas créer de doublon, ne pas se déclarer local US.
3. Vérification selon méthodes offertes : téléphone (SMS/WhatsApp/appel selon pays), email business, domaine (DNS TXT / meta / fichier / Cloudflare), Shopify (non applicable). Persona peut être exigé ensuite, délai 30 jours si agent publié avant.
4. Flux : CSV conforme à la spécification développeur OpenAI (champs requis à relire le jour même sur developers.openai.com), hébergé en URL directe ou upload ; un produit par ligne, prix/devise/disponibilité/URL/image réels, FR et EN séparés si marchés distincts. Upload réussi ≠ produits affichés : contrôler Issues et un produit témoin.
5. Agent optionnel : relire instructions, tester « prix, livraison, remboursement, WhatsApp », désactiver Publish automatically tant que les réponses ne sont pas exactes ; publication programmée à J+3 si activé.
6. Mesure : Insights mentions (lien/citation ou offre shopping, pas le seul nom) et clics site ; requêtes témoins FR/EN mensuelles journalisées, sans conclure d'un échantillon unique.

## Limites honnêtes
- Gratuit réel pour revendiquer/gérer/insights sans pub selon l'aide officielle ; éligibilité Bénin non garantie, dépend du type, lieu et méthodes de vérification offertes.
- Connecter un flux ne garantit ni recommandation ni affichage shopping ; Instant Checkout historique recentré sur découverte + checkout marchand, pas un droit d'inscription.
- Impact potentiel élevé (découverte IA), effort moyen ; blocage principal = domaine propre + Persona.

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
