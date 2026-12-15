# CRM PME locale Bénin

## Déclencheur
- Use when: construire un CRM simple pour une PME béninoise : clients, prospects WhatsApp, relances, devis et historique d'achats en FCFA.
- Not for: un CRM d'entreprise type Salesforce, du marketing automation de masse, ou un simple carnet d'adresses sans pipeline.

## Avant de construire (questions qui changent le produit)
- Qui vend/sert, où (ville/quartiers), et qui reçoit les commandes au quotidien ?
- Prix, frais, délais et conditions réels validés par le commerçant : ne rien inventer, afficher un état vide honnête plutôt qu'un chiffre fictif.
- Canal principal : WhatsApp seul, paiement en ligne, ou les deux avec repli ?
- Qui administre (rôles) et depuis quel appareil (souvent un téléphone Android entrée de gamme) ?

## Écrans
- Tableau de bord : prospects du jour, relances dues, ventes du mois en FCFA, taux de conversion
- Pipeline kanban : Nouveau, Contacté, Devis envoyé, Négociation, Gagné, Perdu (drag tactile + boutons sur mobile)
- Fiche client : coordonnées, historique échanges, commandes, notes, prochaine relance, bouton WhatsApp direct
- Relances : liste triée par échéance, modèle de message, marquer fait/reporté
- Recherche et filtres : par ville, source (WhatsApp, boutique, bouche-à-oreille), statut, montant

## Modèle de données
- `contacts(id, name, phone_e164 unique, whatsapp_same bool, city, source, tags[], owner_id, created_at)`
- `deals(id, contact_id, title, amount_xof, stage, probability, expected_close, lost_reason)`
- `activities(id, contact_id, deal_id, type: appel|whatsapp|visite|note, body, due_at, done_at)`
- `orders_ref(contact_id, order_id, total_xof, paid_at)`
- Montants en `*_xof` entiers ; téléphones en E.164 (`+22901XXXXXXXX`) ; horodatages UTC, affichage Africa/Porto-Novo.
- Références publiques courtes et non devinables pour les liens clients.

## Règles métier
- Le téléphone est l'identifiant naturel : normaliser en +22901XXXXXXXX, dédupliquer à la saisie avec avertissement
- Chaque prospect a une prochaine action datée ; un deal sans relance depuis 7 jours remonte en alerte
- Montants en FCFA entiers ; pipeline pondéré = somme(montant × probabilité) affichée séparément du brut
- Confidentialité : un vendeur ne voit que ses clients sauf rôle manager ; export réservé à l'admin
- Aucun envoi WhatsApp automatique de masse : les relances ouvrent un message pré-rempli que l'humain envoie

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
- Créer un contact avec un numéro déjà présent : avertissement de doublon, pas de second enregistrement silencieux
- Relance échue hier : visible en tête du tableau de bord avec bouton WhatsApp fonctionnel
- Pipeline mobile : changer d'étape possible au pouce sans drag-and-drop obligatoire
- Test 360 px, 768 px et desktop : zéro débordement, retour présent partout, formulaires lisibles y compris autofill.
- Parcours complet testé sur un vrai téléphone Android avec connexion lente (3G simulée) avant livraison.
- Totaux vérifiés au franc près sur au moins 3 cas (simple, avec livraison/options, avec remise ou acompte).

## Pièges fréquents
- Copier un template e-commerce international : devises décimales, carte bancaire par défaut, adresses postales rigides inadaptées au Bénin.
- Promettre un paiement en ligne avant d'avoir le compte marchand actif et testé en conditions réelles.
- Oublier le repli WhatsApp : c'est le canal de confiance local, le site doit le servir, pas le combattre.
- Laisser des prix, avis ou stocks de démonstration en production.
