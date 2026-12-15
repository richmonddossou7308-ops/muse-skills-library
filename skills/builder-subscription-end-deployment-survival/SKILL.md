---
name: builder-subscription-end-deployment-survival
description: "Use when: planning what happens to builder-deployed sites when the subscription stops (Biela: sites run 30 more days then stop) and preparing survival/export before cancellation. Not for: negotiating builder pricing or recovering an already-deleted account."
---

# Builder IA — piège de l'arrêt 30 jours après abonnement

Piège documenté chez Biela : si l'abonnement s'arrête, les sites déployés tournent encore
  30 jours puis sont arrêtés, restaurés seulement à la reprise d'abonnement. Le Free ne
  déploie rien. Autrement dit, un site client hébergé uniquement via le builder est un
  site en location avec préavis de 30 jours. Cette skill transforme ce piège en plan de
  sortie daté.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Connaître ses dates

- Noter pour chaque site : plan, date de renouvellement, date d'arrêt théorique si non-
  renouvellement (fin de période + 30 jours).

- Renouvellement automatique au prix alors en vigueur, annulation effective en fin de
  période sans remboursement de la période en cours : décider avant, pas après le
  prélèvement.

- Mettre un rappel 15 jours avant chaque échéance critique.

## Préparer la survie dès le premier déploiement

- Code exporté et poussé sur GitHub dès le premier déploiement, pas à la veille de
  l'annulation.

- Domaine propre au client dès que le site est public : l'adresse survit au builder.

- Base de données et médias hors builder ou exportables (dump testé), variables
  d'environnement inventoriées.

- Déploiement de secours prouvé : le même code déployé sur notre Vercel en preview, prêt à
  promouvoir.

## Sortie propre

- Semaine -4 : export final, build local prouvé, déploiement cible en preview validé.

- Semaine -2 : bascule DNS vers l'hébergement cible, redirections, contrôle fumée.

- Après bascule : seulement alors annuler l'abonnement ; garder le compte builder en lecture
  jusqu'à confirmation que tout tourne ailleurs.

## Exemple concret

Exemple : site client déployé via builder en décembre, abonnement jusqu'au 31 janvier.
  Plan : export GitHub immédiat, domaine propre en janvier, bascule Vercel mi-janvier,
  annulation après 7 jours de production stable ailleurs. Aucun jour d'arrêt subi.

## Pièges à éviter

- Découvrir la règle des 30 jours après l'annulation.

- Croire que « restauré à la reprise » protège le client : pendant l'arrêt, le site est mort
  et le SEO aussi.

- Annuler d'abord, exporter ensuite.

## Critères d'acceptation

- [ ] Dates d'échéance et d'arrêt connues et rappelées.

- [ ] Export + déploiement de secours prouvés avant annulation.

- [ ] Bascule DNS faite avant la fin d'abonnement.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

