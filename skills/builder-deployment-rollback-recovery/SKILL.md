---
name: builder-deployment-rollback-recovery
description: "Use when: a builder or Vercel deployment breaks production and you must roll back fast, then recover forward safely including database caveats. Not for: blue-green/canary platform engineering or disaster recovery of a whole cloud account."
---

# Builder IA — rollback de déploiement et reprise

Le rollback n'est pas un aveu d'échec, c'est la moitié du déploiement. Depuis un builder,
  la tentation est de re-prompter l'agent pour « réparer » en production ; la bonne
  réponse est de revenir à la dernière version saine en minutes, puis de corriger au calme
  en staging.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Revenir d'abord

- Identifier le dernier déploiement sain (commit + URL) dans l'historique Vercel/builder ;
  promouvoir/rollback vers lui immédiatement.

- Vérifier le retour sur le domaine réel en mobile : accueil, parcours d'achat, contact.

- Communiquer : client informé en une phrase, pas de silence pendant l'incident.

## Le piège base de données

- Un rollback de code ne défait pas une migration de base : si le nouveau code a migré le
  schéma, l'ancien code peut ne plus lire les données.

- D'où la règle : migrations rétrocompatibles (ajouter avant de retirer), sauvegarde Neon
  avant migration prod, restauration testée.

- Si les données sont touchées : geler les écritures, restaurer la sauvegarde, rejouer ce
  qui peut l'être, documenter la perte éventuelle sans la minimiser.

## Corriger puis redéployer

- Reproduire le bug en staging avec le commit fautif ; corriger, tester, preview, puis
  promotion normale.

- Post-mortem court : cause, détection, temps de retour, règle ajoutée pour ne pas répéter.

- Garder l'historique des déploiements propre : chaque prod identifiée par commit permet un
  rollback ciblé.

## Exemple concret

Exemple : déploiement builder du soir casse le panier (bouton payer invisible en mobile).
  Rollback Vercel vers le déploiement de la veille en 3 minutes, boutique de nouveau
  vendable, correction faite le lendemain en staging et redéployée après QA 360 px.

## Pièges à éviter

- Re-prompter l'agent en production pendant que les clients voient le bug.

- Rollback sans vérifier le domaine réel, seulement le tableau de bord.

- Migrer la base en prod sans sauvegarde ni rétrocompatibilité.

## Critères d'acceptation

- [ ] Retour à la version saine en minutes, vérifié sur le domaine.

- [ ] Impact données évalué et traité explicitement.

- [ ] Cause et prévention consignées avant redéploiement.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.


## Vérifications complémentaires

- Garder au moins deux déploiements sains antérieurs identifiés
  pour pouvoir reculer de plus d'un pas si nécessaire.
- Après rollback, vérifier aussi les tâches de fond et les
  webhooks de paiement, pas seulement les pages visibles.
- Noter l'heure de début et de fin d'incident pour le compte
  rendu client.
- Rejouer le scénario fautif en staging avant tout redéploiement.
