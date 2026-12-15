---
name: ai-builder-token-budget-estimator
description: "Use when: estimer avant de commencer le budget tokens et le coût réel d'un projet sur un builder IA (Biela et équivalents), par prompt, itération et heure de workspace. Not for: l'optimisation des coûts d'API LLM en production (voir llm-cost-optimization) ni le choix de longueur de réponse (voir token-budget-advisor)."
---

# Estimation tokens et coûts d'un builder IA

Sur un builder IA, on ne paie pas un prix fixe : chaque plan, génération, test, correction et heure de workspace consomme des tokens. Sans estimation, un essai gratuit fond en quelques prompts et un abonnement se vide avant la livraison. Cette skill chiffre avant de dépenser.

## 1. Les postes de consommation

- Planification et génération initiale : proportionnels à la taille et au nombre d'écrans.
- Itérations de correction : le poste caché — prévoir au moins autant que la génération initiale.
- Tests automatiques et régénérations d'images/vidéo : facturés en tokens ou en quotas séparés selon le plan.
- Workspace allumé : chez Biela, environ 54K tokens par heure après le temps gratuit inclus (vérifié 12 déc. 2026 sur la page pricing officielle ; revérifier avant tout engagement).

## 2. Méthode d'estimation

- Découper le projet en écrans et parcours ; estimer génération + 2 à 3 itérations par écran.
- Ajouter les heures de workspace réalistes, y compris les temps d'attente preview allumée.
- Convertir en plan ou en packs : chez Biela, packs valables 30 jours et réservés aux plans payants ; aucun report des tokens de plan.
- Ajouter les coûts hors builder : domaine, hébergement, base, e-mail/SMS, paiement, APIs appelées par l'app.

## 3. Budget par prompt

- Un prompt = une intention claire et bornée ; les prompts fourre-tout coûtent cher et corrigent mal.
- Préparer hors builder (textes, structure, données) pour ne payer que la génération.
- Regrouper les petites retouches en une itération plutôt que dix micro-prompts.
- Suivre la consommation réelle après chaque session et recalibrer l'estimation.

## 4. Seuils d'alerte

- À 50 % du budget : vérifier que les parcours critiques sont déjà debout.
- À 80 % : geler le périmètre, finir et exporter avant toute nouveauté.
- Toujours garder une réserve pour la correction finale et l'export du code.

## 5. Présentation honnête au client

- Devis en FCFA avec hypothèses écrites : nombre d'écrans, itérations incluses, coûts tiers séparés.
- Ne jamais promettre un prix fixe builder sans marge d'itérations.

## Porte de sortie (checklist)

- [ ] Estimation par écran + itérations
- [ ] Workspace chiffré
- [ ] Coûts tiers séparés
- [ ] Seuils 50/80 % suivis

## Pièges à éviter

- Estimer la seule génération initiale.
- Laisser le workspace tourner sans usage.
- Promettre un forfait sans réserve d'itérations.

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
