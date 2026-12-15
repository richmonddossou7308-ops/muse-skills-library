---
name: ai-builder-dependency-supply-chain-audit
description: "Use when: auditer les bibliothèques que le builder IA a installées : vulnérabilités, licences, paquets abandonnés ou inventés, scripts d'installation. Not for: la mise à jour générale d'un parc applicatif mature ni le choix d'architecture."
---

# Dépendances et chaîne d'approvisionnement du code généré

Un builder installe des dizaines de paquets sans les justifier, parfois des versions anciennes, parfois des noms qui n'existent pas — porte ouverte aux paquets malveillants qui prennent ces noms. Cette skill fait l'inventaire et le ménage avant production.

## 1. Inventaire

- Lister dépendances directes et leur rôle réel dans l'app ; retirer celles qu'aucun code n'importe.
- Vérifier que chaque paquet existe sur le registre officiel, avec un historique et des mainteneurs plausibles.
- Repérer les doublons fonctionnels (trois bibliothèques de dates, deux clients HTTP).
- Figer les versions par le fichier de verrouillage commité dans le dépôt.

## 2. Vulnérabilités et licences

- Analyse de vulnérabilités connues (Codacy local et audit du gestionnaire de paquets) ; critiques corrigées avant déploiement.
- Licences compatibles avec l'usage commercial visé ; signaler copyleft fort et licences non commerciales.
- Paquets abandonnés ou sans correctif : remplacer ou isoler, décision écrite.

## 3. Scripts et provenance

- Scripts d'installation des paquets : vérifier ce qu'ils exécutent ; méfiance envers tout téléchargement opaque.
- Sources officielles uniquement ; pas de paquet installé depuis une archive de provenance inconnue.
- Mises à jour : par petits lots testés (smoke tests), jamais tout d'un coup la veille d'un lancement.

## 4. Trace

- Rapport daté : paquets retirés, mis à jour, risques acceptés et pourquoi.
- Rejouer après chaque régénération : le builder réinstalle volontiers ce qu'on a retiré.

## Porte de sortie (checklist)

- [ ] Inventaire justifié
- [ ] Vulnérabilités critiques à zéro
- [ ] Licences compatibles
- [ ] Verrouillage commité

## Pièges à éviter

- Paquet inventé par le modèle installé sans vérifier.
- Tout mettre à jour d'un coup sans tests.
- Ignorer les licences en usage commercial.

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
