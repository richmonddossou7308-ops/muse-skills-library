---
name: generated-app-performance-budget
description: "Use when: mesurer et corriger la lenteur des apps générées par IA : poids des pages, images, scripts, requêtes et fluidité perçue sur mobile et connexion lente. Not for: l'optimisation SEO (voir core-web-vitals et frontend-lighthouse pour les métriques détaillées)."
---

# Budget performance des apps générées

Une app générée charge souvent trop de scripts, d'images pleine taille et de requêtes en cascade. Au Bénin, beaucoup d'utilisateurs sont sur mobile et connexion variable : la fluidité premium se mesure, elle ne se déclare pas. Cette skill fixe un budget et le tient.

## 1. Mesurer avant de corriger

- Temps d'affichage utile et d'interactivité sur mobile émulé lent, écrans principaux.
- Poids total par page, nombre de requêtes, plus gros fichiers.
- Requêtes base de données : nombre par écran, lenteurs, absence de pagination.
- Fluidité de défilement : animations qui saccadent, vidéos qui démarrent toutes ensemble.

## 2. Budget de la maison

- Page principale légère et rapide sur 4G moyenne ; images compressées et dimensionnées à l'affichage.
- Chargement paresseux des médias hors écran ; aucune vidéo lourde en lecture automatique multiple.
- Scripts tiers justifiés un par un ; retirer les trackers et bibliothèques inutilisés du code généré.
- Listes paginées ou virtualisées ; jamais mille lignes d'un coup.

## 3. Corrections fréquentes

- Redimensionner et compresser les images générées ; formats modernes quand supportés.
- Découper le code par route ; différer ce qui n'est pas visible.
- Mettre en cache ce qui est stable ; invalider proprement après mise à jour.
- Côté base : index sur les filtres fréquents, requêtes regroupées.

## 4. Preuve

- Mesures avant/après dans le rapport, mêmes écrans, mêmes conditions.
- Vérification sur téléphone réel quand possible : le verdict de l'utilisateur prime sur le score.
- Budget revérifié après chaque régénération importante.

## Porte de sortie (checklist)

- [ ] Mesures avant/après
- [ ] Images dimensionnées et paresseuses
- [ ] Scripts tiers justifiés
- [ ] Fluidité vérifiée sur mobile

## Pièges à éviter

- Optimiser sans mesurer.
- Images pleine taille partout.
- Score de laboratoire contre usage réel lent.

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
