---
name: ai-builder-model-choice
description: "Use when: choisir entre Sonnet, Haiku, Opus et équivalents gratuits ou locaux selon la tâche dans un builder IA, en tenant compte du coût en tokens et de la qualité du code. Not for: le routage de modèles média (image/vidéo) ni l'entraînement de modèles."
---

# Choix de modèle dans un builder IA

Les builders proposent plusieurs modèles : chez Biela, Sonnet et Haiku en gratuit, Opus ajouté en payant (12 déc. 2026). Le modèle le plus fort partout brûle le budget ; le plus faible partout produit du code à corriger. Cette skill affecte le modèle à la tâche.

## 1. Profils de tâches

- Structurant et risqué (architecture, auth, paiement, permissions, migrations) : modèle le plus capable disponible.
- Génération d'écrans et de CRUD standard : modèle équilibré type Sonnet.
- Retouches bornées, textes, renommages, petites corrections : modèle rapide type Haiku.
- Relecture et chasse aux failles : modèle capable, contexte frais, sans l'historique complaisant de la génération.

## 2. Coût contre correction

- Un modèle faible qui exige trois itérations coûte plus qu'un modèle fort en une passe : comparer coût total, pas prix par prompt.
- Sur les parcours critiques, la qualité prime : une faille de paiement coûte plus que tous les tokens économisés.
- Sur le cosmétique, la vitesse prime : ne pas payer Opus pour changer une couleur.

## 3. Équivalents gratuits et locaux

- Modèles gratuits hébergés : quotas, files d'attente et qualité variable ; vérifier conditions et propriété du code produit.
- Modèles locaux sur cette machine : aucun GPU, RAM limitée — petits modèles seulement, lents ; réservés aux tâches simples et hors ligne.
- Ne jamais brancher une clé API personnelle dans un builder sans comprendre où elle est stockée (voir secrets).

## 4. Discipline d'usage

- Noter modèle, tâche, consommation et résultat : la grille s'améliore avec les mesures.
- Changer de modèle en cours de projet : retester les parcours critiques après la première génération du nouveau modèle.
- Ne pas régénérer un écran validé avec un autre modèle pour une retouche mineure.

## Porte de sortie (checklist)

- [ ] Modèle affecté par type de tâche
- [ ] Coût total comparé, corrections incluses
- [ ] Mesures notées
- [ ] Parcours critiques retestés après changement

## Pièges à éviter

- Modèle maximal pour tout, budget fondu.
- Modèle minimal sur auth/paiement.
- Régénérer du validé pour du cosmétique.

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
