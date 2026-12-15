# Booking avec acompte Mobile Money

## Déclencheur
- Use when: construire une réservation de service (salle, prestation, location) sécurisée par un acompte Mobile Money, solde à l'arrivée.
- Not for: une billetterie d'événement public, une réservation hôtelière multi-chambres (voir hotel-auberge-reservation-directe), ou un agenda sans paiement.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Catalogue de prestations avec durée, prix FCFA, acompte exigé affiché dès la fiche
- Calendrier de disponibilités : créneaux libres/occupés, fuseau Africa/Porto-Novo
- Formulaire réservation : nom, téléphone, date, options, récapitulatif acompte + solde
- Paiement acompte : redirection prestataire ou instructions Mobile Money + preuve
- Confirmation : référence, QR ou code de réservation, conditions d'annulation, bouton WhatsApp
- Admin : agenda, blocages manuels, acomptes reçus, no-shows, remboursements

## Modèle de données
- `services(id, name, duration_min, price_xof, deposit_type: fixed|percent, deposit_value, buffer_min)`
- `resources(id, name, capacity)`
- `bookings(id, ref, service_id, resource_id, customer_name, phone_e164, starts_at, ends_at, total_xof, deposit_xof, balance_xof, status: hold|confirmed|cancelled|no_show|done)`
- `payments(id, booking_id, amount_xof, status, provider_ref)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Créneau bloqué en 'hold' 15 minutes pendant le paiement, libéré automatiquement si l'acompte n'arrive pas
- Anti-double-réservation en base : contrainte d'exclusion sur (resource_id, période) ou verrou transactionnel, pas seulement un contrôle applicatif
- Politique d'annulation écrite avant paiement : délai, acompte remboursé/reporté/perdu, sans ambiguïté
- Rappel WhatsApp pré-rempli la veille (lien wa.me), pas d'envoi automatique non consenti
- Solde affiché partout où l'acompte est affiché ; jamais découvrir le solde à l'arrivée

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
- Deux clients visent le même créneau en même temps : un seul obtient le hold, l'autre voit un message clair
- Acompte payé après expiration du hold : réservation à revalider manuellement, pas de confirmation silencieuse sur un créneau repris
- Annulation dans le délai : statut et remboursement suivent la politique affichée
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
