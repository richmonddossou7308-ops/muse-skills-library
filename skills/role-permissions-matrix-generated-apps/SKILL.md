---
name: role-permissions-matrix-generated-apps
description: "Use when: définir et vérifier les rôles (visiteur, membre, vendeur, admin, super-admin) et leurs permissions dans une app générée par IA, côté serveur comme côté interface. Not for: les permissions de fichiers Linux ni la gestion d'identité d'entreprise (SSO, annuaire)."
---

# Matrice rôles et permissions d'une app générée

Les builders génèrent volontiers un rôle admin tout-puissant, des pages cachées mais accessibles par URL, et des contrôles uniquement visuels. Cette skill transforme les rôles en matrice explicite, puis vérifie chaque case par l'exécution.

## 1. Définir les rôles réels

- Partir des usages : qui consulte, qui achète, qui vend, qui modère, qui administre, qui voit l'argent.
- Chaque rôle : périmètre, données visibles, actions permises, actions interdites nommément.
- Séparer admin métier et super-admin technique ; le compte du propriétaire n'est pas le compte quotidien.
- Prévoir suspension et retrait de rôle sans suppression des données historiques.

## 2. Matrice action par rôle

- Lignes : actions (voir, créer, modifier, supprimer, rembourser, exporter, inviter). Colonnes : rôles. Cases : oui, non, seulement les siens.
- « Seulement les siens » exige un contrôle de propriété côté serveur sur chaque ressource.
- Toute case vide est un non : le défaut est le refus, pas l'autorisation.
- Valider la matrice avec le propriétaire avant génération ou correction.

## 3. Application côté serveur

- Chaque endpoint et chaque requête base vérifie rôle et propriété ; masquer un bouton ne protège rien.
- Le rôle vient de la session/base, jamais d'un paramètre envoyé par le navigateur.
- Changement de rôle : réservé au niveau supérieur, journalisé, jamais auto-attribuable via le profil.
- Actions sensibles (remboursement, export, suppression) : confirmation et trace qui/quand/quoi.

## 4. Vérification par comptes de test

- Un compte de test par rôle, données de test identifiables et purgeables.
- Pour chaque case « non » : tenter l'action par URL directe et par appel API, pas seulement via l'interface.
- Pour chaque « seulement les siens » : tenter la ressource d'un autre compte.
- Consigner résultats et écarts ; un écart sur l'argent ou les données personnelles est bloquant.

## Porte de sortie (checklist)

- [ ] Rôles et interdits nommés
- [ ] Matrice validée, défaut = refus
- [ ] Contrôles serveur prouvés par appels directs
- [ ] Journal des actions sensibles

## Pièges à éviter

- Contrôle uniquement dans l'interface.
- Admin unique partagé par toute l'équipe.
- Rôle lu depuis le navigateur.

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
