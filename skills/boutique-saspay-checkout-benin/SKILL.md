# Checkout SASPay Bénin

## Déclencheur
- Use when: brancher un paiement en ligne béninois (MTN MoMo, Moov Money, Celtiis Cash, carte) via une session de checkout hébergée SASPay sur un site Next.js.
- Not for: une commande WhatsApp sans paiement en ligne, un abonnement récurrent (voir abonnement-saas-mobile-money), ou Stripe/Paystack qui n'acceptent pas le Bénin en direct.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Panier et récapitulatif avant paiement : montant, frais éventuels, total débité affiché avant redirection
- Redirection vers la page de paiement hébergée du prestataire
- Retour succès : confirmation, référence, reçu téléchargeable, bouton retour accueil
- Retour échec/annulation : message clair, bouton Réessayer, panier conservé
- Admin paiements : sessions, statuts, rapprochement commande/paiement, export

## Modèle de données
- `payments(id, order_id, provider='saspay', provider_session_id, amount_xof, fee_xof, net_xof, status, method, created_at, paid_at)`
- `orders(..., payment_status: unpaid|pending|paid|failed|refunded)`
- `webhook_events(id, provider, event_id unique, payload jsonb, processed_at)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Création de session côté serveur uniquement ; la clé secrète du prestataire ne transite jamais par le navigateur et vit en variable d'environnement serveur
- Montant recalculé côté serveur depuis la base ; ne jamais faire confiance au montant envoyé par le client
- Le statut 'payé' vient du webhook signé ou d'une vérification serveur de la session, jamais de la seule page de retour (return_url)
- Idempotence : event_id de webhook unique en base, un webhook rejoué ne double ni le crédit ni le stock
- Afficher qui paie les frais (ajoutés au client ou déduits du net marchand) avant le paiement ; vérifier le réglage réel du compte, ne pas supposer
- Flutterwave : Mobile Money non disponible pour un compte béninois selon sa couverture publique (XOF limité à d'autres pays) ; ne le proposer qu'après vérification du compte, SASPay/FedaPay/KkiaPay sont les voies locales à vérifier
- Ne jamais demander le code PIN Mobile Money sur le site ; la validation se fait chez l'opérateur/prestataire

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
- Paiement test réussi : commande passe 'paid' une seule fois même si le webhook arrive deux fois
- Fermer l'onglet pendant le paiement puis revenir : le statut se resynchronise par vérification serveur
- Montant modifié côté navigateur : le serveur rejette ou recalcule, aucun paiement au mauvais montant
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
