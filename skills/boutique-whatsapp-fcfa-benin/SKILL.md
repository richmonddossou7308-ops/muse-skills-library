# Boutique WhatsApp FCFA Bénin

## Déclencheur
- Use when: construire une boutique en ligne béninoise où le panier se transforme en commande WhatsApp pré-remplie, prix en FCFA (XOF), sans compte client obligatoire.
- Not for: un paiement en ligne intégré (voir boutique-saspay-checkout-benin), une marketplace multi-vendeurs, ou un catalogue sans commande.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Accueil : hero produit phare, catégories, best-sellers, numéro WhatsApp visible dès le premier écran
- Catalogue : grille 2 colonnes mobile, filtres catégorie/prix, recherche, badge stock
- Fiche produit : galerie, variantes (taille/couleur), prix FCFA, quantité, bouton Commander sur WhatsApp
- Panier : lignes modifiables, sous-total, frais de livraison par zone, total exact
- Confirmation : récapitulatif, nom, téléphone, quartier/ville, mode retrait ou livraison, envoi WhatsApp
- Admin : produits, prix, stock, zones de livraison, numéro de réception des commandes

## Modèle de données
- `products(id, slug, name, description, price_xof int, compare_at_xof, stock, active, category_id)`
- `product_variants(id, product_id, label, sku, price_delta_xof, stock)`
- `categories(id, slug, name, sort_order)`
- `delivery_zones(id, name, fee_xof, delay_label, active)`
- `orders(id, ref, customer_name, phone_e164, zone_id, subtotal_xof, delivery_fee_xof, total_xof, status, channel='whatsapp', created_at)`
- `order_items(id, order_id, product_id, variant_label, qty, unit_price_xof)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Prix toujours entiers en FCFA, formatés « 15 000 F » avec espace insécable, jamais de décimales XOF
- Le message WhatsApp contient ref commande, chaque ligne (produit, variante, quantité, prix), livraison et total ; le client relit avant d'envoyer, rien n'est envoyé automatiquement
- Numéro béninois : format wa.me/22901XXXXXXXX (10 chiffres nationaux commençant par 01, le 0 est conservé après 229), texte encodé encodeURIComponent, sauts de ligne %0A
- Commande enregistrée en base AVANT l'ouverture de WhatsApp, statut 'en_attente_whatsapp' ; si le client n'envoie pas, la commande reste traçable et relançable
- Stock décrémenté seulement à la confirmation manuelle du vendeur, pas au clic, pour éviter les ruptures fantômes
- Aucun prix, numéro ou délai inventé : tout vient de la base ou de la configuration admin validée par le commerçant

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
- Panier de 3 produits : le message WhatsApp reçu contient les 3 lignes et un total égal au total affiché, au franc près
- Sur 360 px de large, aucun texte ne déborde des cartes, prix et bouton restent visibles sans scroll horizontal
- Produit en rupture : bouton désactivé avec mention « Rupture de stock », jamais de commande possible
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
