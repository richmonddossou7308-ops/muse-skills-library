---
name: ai-builder-secrets-vault-hygiene
description: "Use when: placer et protéger les clés Supabase, SASPay, Flutterwave et autres secrets d'une app générée par IA, hors du chat, du code et du dépôt Git. Not for: l'audit général des fichiers .env d'un parc existant (voir env-secrets-manager)."
---

# Secrets et clés d'API des apps générées

Un builder IA demande souvent les clés dans le prompt ou les écrit dans le code généré. Une clé collée dans un chat, un prompt ou un dépôt est une clé compromise. Cette skill fixe où vivent les secrets, lesquels peuvent être publics, et comment réagir en cas de fuite.

## 1. Classer chaque clé

- Publique par conception : clé anon Supabase (protégée par RLS), clé publique de paiement, identifiant d'analytics. Publique ne veut pas dire sans contrôle : RLS et restrictions de domaine obligatoires.
- Secrète absolue : clé service_role Supabase, clé secrète SASPay/Flutterwave, secret de webhook, mot de passe de base, token d'API IA. Jamais côté navigateur, jamais dans le code.
- En cas de doute, traiter comme secrète.

## 2. Où vivent les secrets

- Variables d'environnement de l'hébergeur (Vercel, Supabase, Neon) saisies dans son interface sécurisée, jamais transmises en clair dans une conversation.
- Fichier .env local ignoré par Git, jamais commité ; un fichier d'exemple sans valeurs peut documenter les noms attendus.
- Coffre de secrets de l'équipe pour la conservation ; accès nominatif, pas de partage par messagerie.
- Le builder reçoit les noms des variables, pas leurs valeurs : le code lit l'environnement.

## 3. Contrôles avant déploiement

- Rechercher dans tout le dépôt les motifs de clés (préfixes connus, longues chaînes) et dans l'historique Git.
- Vérifier que les erreurs et logs ne renvoient ni clé, ni chaîne de connexion, ni en-tête d'autorisation.
- Vérifier que le bundle navigateur ne contient aucune clé secrète : inspecter le JavaScript servi.
- Restreindre chaque clé : domaine, IP si possible, permissions minimales, environnement séparé test/production.

## 4. Fuite suspectée : rotation immédiate

- Révoquer et régénérer la clé chez le fournisseur d'abord, nettoyer ensuite : retirer du code ne suffit pas.
- Chercher l'usage abusif dans les journaux du fournisseur (appels, montants, origines).
- Mettre à jour la variable d'environnement, redéployer, vérifier les parcours critiques.
- Noter date, cause et périmètre ; changer aussi les secrets voisins exposés au même endroit.

## 5. Règles de conversation

- Ne jamais coller un secret dans un prompt de builder, un chat ou un ticket, même « juste pour tester ».
- Si un outil exige la clé dans son interface, l'y saisir directement dans le champ prévu, jamais via un intermédiaire.
- Masquer les secrets dans captures d'écran et rapports.

## Porte de sortie (checklist)

- [ ] Chaque clé classée publique/secrète
- [ ] Secrets uniquement en variables d'environnement
- [ ] Dépôt et bundle navigateur inspectés
- [ ] Procédure de rotation connue

## Pièges à éviter

- Clé service_role dans le front-end « parce que ça marche ».
- Secret commité puis simplement supprimé sans rotation.
- Partager une clé par WhatsApp ou e-mail.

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
