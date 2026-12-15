---
name: ai-builder-critical-flows-audit
description: "Use when: tester de bout en bout inscription, connexion, paiement et permissions d'une app générée par IA avant ouverture au public. Not for: les tests unitaires d'une fonction isolée ni le design des écrans."
---

# Audit des parcours critiques d'une app générée

Les parcours critiques sont ceux où une erreur coûte un utilisateur, de l'argent ou des données : inscription, connexion, réinitialisation, paiement, changement de rôle, suppression de compte. Un builder les génère souvent en surface. Cette skill les éprouve comme un utilisateur réel, puis comme un utilisateur malveillant.

## 1. Cartographier les parcours

- Inscription → confirmation e-mail/téléphone → première connexion → profil complet.
- Connexion → session → déconnexion → session expirée → retour à l'écran demandé.
- Mot de passe oublié → lien/code → nouveau mot de passe → anciennes sessions invalidées.
- Achat → paiement (SASPay/Flutterwave en FCFA) → confirmation → reçu → accès débloqué.
- Admin : création de rôle, suspension, remboursement, export de données.

## 2. Scénarios heureux et malheureux

- Chaque parcours : cas normal, champ invalide, abandon en cours, double soumission, retour arrière.
- Paiement : montant modifié dans le navigateur, callback rejoué, paiement abandonné puis repris, devise et frais affichés avant validation.
- Inscription : e-mail déjà pris, code expiré, lien réutilisé, inscription sans confirmation puis accès aux zones protégées.
- Permissions : URL directe vers une page admin en étant simple membre ; accès à la commande d'un autre client en changeant l'identifiant.

## 3. Preuves exigées

- Capture ou journal de chaque scénario avec résultat observé, pas seulement « ça marche ».
- Vérifier en base : la ligne créée, son propriétaire, son statut, son horodatage.
- Vérifier les e-mails/messages réellement reçus et leur contenu (liens, montants, expéditeur).
- Mesurer le temps de chaque étape sur mobile et connexion lente : fluidité premium ou rien.

## 4. Critères d'arrêt

- Paiement accepté sans vérification serveur du montant ou du statut : arrêt immédiat.
- Un rôle peut voir ou modifier les données d'un autre : arrêt immédiat.
- Réinitialisation de mot de passe réutilisable ou sans expiration : arrêt immédiat.
- Parcours sans retour possible (aucun bouton retour, impasse) : majeur, à corriger avant lancement.

## Porte de sortie (checklist)

- [ ] Parcours cartographiés
- [ ] Scénarios malheureux testés
- [ ] Preuves en base et messages reçus
- [ ] Aucun critère d'arrêt déclenché

## Pièges à éviter

- Tester uniquement le cas heureux.
- Tester en admin seulement.
- Croire l'écran de confirmation sans vérifier la base.

## Contexte maison

- Utilisateur : [nom] [nom] (Bénin) ; apps clients et concours, Next.js, Neon/Supabase, SASPay/Flutterwave en FCFA.
- Règles : fluide premium, zéro débordement de texte, retour possible partout, mobile-first, aucun filigrane promis sans vérification.
- Honnêteté : prix, quotas et limites vérifiés sur la source officielle et datés ; aucun paiement, compte ou clé créé sans accord explicite ; jamais plusieurs comptes gratuits.

## Procédure pas à pas

1. Définir le périmètre exact avant de commencer : quelle app, quel environnement, quelles données, quel niveau d'accès.
2. Rassembler les preuves existantes : export du code, captures, journaux, rapports précédents datés.
3. Appliquer les contrôles de cette skill dans l'ordre, du plus risqué au plus cosmétique.
4. Noter chaque constat avec son emplacement précis (écran, fichier, table ou parcours) et sa gravité.
5. Corriger ou faire corriger, puis rejouer le contrôle qui a échoué, pas seulement relire la promesse.
6. Clore par un verdict écrit : conforme, conforme avec réserves datées, ou bloqué avec raisons.

## Rapport de livraison attendu

- Périmètre et date du contrôle, version du code ou de l'app examinée.
- Constats classés bloquant / majeur / mineur, chacun avec preuve observable.
- Corrections appliquées et résultat du re-contrôle pour chaque constat.
- Réserves restantes assumées, avec échéance et responsable.
- Décision finale explicite : déployer, déployer avec réserves, ou ne pas déployer.

## Quand escalader à l'utilisateur

- Un constat touche l'argent réel, les données personnelles ou les accès admin.
- La correction exige un paiement, un nouveau compte, une clé ou un changement de plan.
- Le builder impose une limite (quota, modèle, déploiement) qui empêche de finir proprement.
- Deux options valables s'opposent (coût contre qualité, vitesse contre sécurité) : présenter les deux chiffrées.
- Le doute subsiste sur la propriété du code, un filigrane ou une clause des CGU avant usage commercial.
