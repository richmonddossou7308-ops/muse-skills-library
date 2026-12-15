---
name: post-generation-smoke-tests
description: "Use when: mettre en place des smoke tests et un contrôle de build automatiques après chaque génération ou régénération d'app par un builder IA, y compris via son agent Testing. Not for: une suite de tests exhaustive d'un produit mature ni les tests unitaires fins (voir e2e-testing)."
---

# Tests automatiques après génération d'app IA

Chaque régénération peut casser ce qui marchait. L'agent Testing d'un builder est utile mais non suffisant : il teste ce qu'il a généré, avec ses angles morts. Cette skill définit un filet minimal, rapide et indépendant, rejoué après chaque génération.

## 1. Le filet minimal

- Build et typecheck : échec = livraison refusée, sans discussion.
- Démarrage de l'app et réponse de la page d'accueil et des routes principales.
- Parcours critiques en fumée : inscription/connexion, création d'un élément, paiement en mode test, page admin refusée aux non-admins.
- Aucune erreur console bloquante sur les écrans principaux, mobile et bureau.

## 2. Outils adaptés

- Playwright déjà présent dans la bibliothèque pour les parcours navigateur ; comptes de test dédiés par rôle.
- Requêtes HTTP simples pour les endpoints et webhooks, avec réponses attendues écrites à l'avance.
- Agent Testing du builder en complément : lire son rapport, ne pas le croire sur parole, rejouer les cas critiques hors builder.
- Données de test isolées et purgeables ; jamais de test d'écriture sur la production réelle.

## 3. Déclenchement

- Après chaque génération, régénération partielle, changement de modèle ou de prompt structurant.
- Avant chaque déploiement, même « petit correctif » généré.
- Résultats datés et conservés : la régression se voit en comparant, pas en se souvenant.

## 4. Lire les échecs

- Un smoke test rouge bloque ; on corrige la cause, on ne désactive pas le test.
- Distinguer échec produit, échec de données de test, échec d'environnement ; noter lequel.
- Si le builder « corrige » en régénérant, rejouer tout le filet, pas seulement le cas cassé.

## 5. Budget temps

- Le filet doit tenir en quelques minutes pour être réellement rejoué ; sinon le découper en fumée rapide et suite complète nocturne.
- Prioriser les parcours argent/données/permissions sur les écrans vitrines.

## Porte de sortie (checklist)

- [ ] Build + typecheck verts
- [ ] Parcours critiques en fumée verts
- [ ] Rapport daté conservé
- [ ] Aucun test désactivé pour passer

## Pièges à éviter

- Croire le rapport de l'agent Testing sans rejouer.
- Tester sur les vraies données clients.
- Corriger en régénérant sans retester le reste.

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
