# Marketplace vendeurs locaux Bénin

## Déclencheur
- Use when: construire une marketplace béninoise multi-vendeurs : boutiques vendeurs, catalogue commun, commande par vendeur, commission et reversement Mobile Money.
- Not for: une boutique mono-vendeur (voir boutique-whatsapp-fcfa-benin) ou une marketplace internationale avec expédition transfrontalière.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Accueil : recherche, catégories, vendeurs mis en avant, produits récents
- Page vendeur : identité, ville, note, catalogue, bouton WhatsApp vendeur
- Fiche produit : vendeur identifié, prix FCFA, stock, livraison par zone
- Panier multi-vendeurs : sous-panier par vendeur, frais de livraison par vendeur, total global
- Espace vendeur : produits, commandes reçues, solde, demandes de reversement
- Admin plateforme : validation vendeurs, modération produits, commissions, litiges

## Modèle de données
- `sellers(id, shop_name, owner_name, phone_e164, city, momo_number, commission_rate, status: pending|approved|suspended)`
- `products(..., seller_id, moderation_status)`
- `orders(id, buyer_phone, status) + sub_orders(id, order_id, seller_id, subtotal_xof, delivery_fee_xof, commission_xof, seller_net_xof, status)`
- `payouts(id, seller_id, amount_xof, method, provider_ref, status, requested_at, paid_at)`
- `reviews(id, sub_order_id, rating, body, created_at)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Chaque sous-commande est indépendante : un vendeur en rupture n'annule pas les autres
- Commission calculée et figée à la commande (taux du moment), jamais recalculée après coup
- Reversement vendeur seulement après livraison confirmée + délai de litige annoncé
- Vendeur suspendu : produits masqués immédiatement, commandes en cours restent honorables et visibles en admin
- Coordonnées directes du vendeur masquées avant commande si la plateforme veut éviter le contournement ; règle annoncée aux vendeurs
- Aucun produit, prix ou avis fictif de démonstration en production : catalogue réel ou vide assumé

## Stack recommandée
- Next.js (App Router) + TypeScript, déploiement Vercel ; rendu serveur pour les pages publiques (SEO, partage WhatsApp/Facebook avec Open Graph).
- Base PostgreSQL Neon ou Supabase ; migrations versionnées ; contraintes en base pour les invariants métier, pas seulement du code applicatif.
- Auth admin simple et robuste (sessions httpOnly) ; pas de compte client obligatoire quand WhatsApp suffit.
- Images : stockage objet + redimensionnement ; photos réelles du commerçant, compressées en WebP.
- Secrets en variables d'environnement serveur uniquement ; aucun secret dans le code ou le navigateur.
- Sauvegardes base automatiques vérifiées par une restauration test, pas seulement activées.

## Paiements Bénin (honnête)
- FCFA = XOF, montants entiers ; format « 15 000 F ».
- Mobile Money dominant : MTN MoMo, Moov Money, Celtiis Cash ; agrégateurs locaux à vérifier au cas par cas (SASPay, FedaPay, KkiaPay) : compte marchand, frais réels, délais de reversement.
- Stripe/Paystack n'acceptent pas le Bénin en direct ; Flutterwave Mobile Money ne couvre pas le Bénin selon sa couverture publique. Ne jamais promettre un moyen non vérifié sur le compte réel.
- Toujours proposer le repli commande WhatsApp + paiement à la livraison/retrait quand le paiement en ligne échoue.
- Frais de transaction affichés ou assumés explicitement ; total débité connu avant validation.
- Prérequis réels : compte marchand chez l'agrégateur (pièces d'identité/entreprise selon prestataire), numéro Mobile Money marchand, domaine et hébergement (offres gratuites avec quotas, domaine personnalisé payant).

## Fluidité premium et mobile-first (critères non négociables)
- Mobile-first réel : concevoir à 360 px d'abord, élargir ensuite ; cibles tactiles >= 44 px.
- Zéro débordement de texte : tester noms longs, prix à 7 chiffres, libellés FR longs ; `min-w-0`, troncature avec title, jamais de scroll horizontal.
- Bouton retour visible sur chaque écran secondaire et chaque panneau/modal ; le retour navigateur ne perd ni panier ni formulaire.
- Formulaires lisibles : texte saisi et autofill contrastés (fond clair/texte foncé ou inverse assumé), labels persistants, erreurs sous le champ en français simple.
- Fluidité : images dimensionnées et lazy-loadées, pas de vidéo autoplay en liste, squelettes de chargement, transitions courtes (150-250 ms), respect de prefers-reduced-motion.
- Premier écran qui vend/agit : prix, action principale et contact WhatsApp visibles sans scroll sur téléphone.
- États vides soignés : aucun résultat, panier vide, pas encore de commande = message + action, jamais un blanc.

## Sécurité et confidentialité
- Validation serveur de toutes les entrées ; prix et totaux recalculés côté serveur.
- Données clients minimales, accès par rôle, journalisation des actions sensibles.
- Aucune donnée de démonstration présentée comme réelle en production.
- Liens publics (suivi, reçu) signés ou à référence non devinable, expirables si sensibles.

## Critères d'acceptation testables
- Panier de 2 vendeurs : 2 sous-commandes, 2 livraisons, commissions correctes au franc près
- Vendeur non approuvé : aucun produit visible publiquement
- Reversement demandé avant confirmation de livraison : refusé avec motif
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
