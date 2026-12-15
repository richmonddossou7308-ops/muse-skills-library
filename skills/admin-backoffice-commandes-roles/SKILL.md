# Admin back-office commandes et rôles

## Déclencheur
- Use when: construire le back-office d'une boutique/service béninois : commandes, statuts, rôles équipe, journal d'audit, exports.
- Not for: le dashboard SaaS multi-clients (voir dashboard-saas-pme-benin) ou un CRM commercial.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Commandes : liste filtrable par statut/date/moyen de paiement, recherche par téléphone ou référence
- Détail commande : lignes, client, livraison, paiement, historique des statuts, actions WhatsApp
- Rôles : admin, vendeur, livreur, lecture seule ; permissions par écran
- Journal d'audit : qui a changé quoi et quand, non modifiable par les rôles métier
- Exports : commandes et encaissements CSV, rapport journalier

## Modèle de données
- `users(id, name, phone_e164, role, active)`
- `orders(..., status, assigned_to, updated_at)`
- `order_status_history(id, order_id, from_status, to_status, actor_id, at, note)`
- `audit_log(id, actor_id, entity, entity_id, action, before jsonb, after jsonb, at)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Transitions de statut encadrées : une commande livrée ne revient pas en préparation sans rôle admin et motif
- Données clients (téléphones) visibles selon rôle ; livreur voit seulement ses livraisons du jour
- Toute action sensible (remboursement, annulation, remise) journalisée avec avant/après
- Session admin protégée : mot de passe fort, expiration, pas de compte partagé entre employés
- Recherche par numéro de téléphone tolérante aux formats (+229, espaces, 01...)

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
- Vendeur tente un remboursement : refusé ou soumis à validation selon la règle configurée
- Historique d'une commande reconstitue chaque changement avec auteur et heure
- Export du jour = somme des encaissements affichés, vérifiable
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
