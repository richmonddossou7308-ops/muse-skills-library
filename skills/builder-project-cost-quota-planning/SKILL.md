---
name: builder-project-cost-quota-planning
description: "Use when: estimating the true cost of an AI-builder project (tokens, workspace hours, deploy quotas, third-party fees) and choosing a plan or exit point, in FCFA for a Benin client. Not for: generic SaaS pricing strategy or negotiating enterprise contracts."
---

# Builder IA — coûts, tokens et quotas de projet

Le prix affiché d'un builder n'est pas le coût du projet. Chez Biela : Free 0 $ mais 1M
  tokens une fois, 1 h de workspace, aucun déploiement ; LaunchPad 29 $/mois (10M tokens,
  3 h, 5 déploys), Creator Plus 59 $ (25M, 5 h, 15 déploys), Builder Pro 199 $ (90M, 10 h,
  50 déploys). Packs de tokens en plus (10M = 39 $, valables 30 jours, plan payant
  requis), dépassement workspace ≈ 54K tokens/h, et coûts tiers non couverts (domaine,
  base externe, APIs, e-mail/SMS, paiement). On chiffre avant de promettre.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Estimer la consommation

- Tokens : chaque plan/build/test/correction consomme ; un site vitrine simple et une
  boutique avec panier/paiement ne jouent pas dans la même cour. Mesurer sur le premier
  projet et extrapoler honnêtement.

- Heures workspace : sessions regroupées, prompts préparés hors ligne.

- Déploys : regrouper les corrections, preview locale d'abord.

- Images/vidéo IA incluses limitées (20 images/1 vidéo en LaunchPad) : au-delà, tokens ou
  outils externes.

## Choisir plan ou sortie

- Free = essai unique pour découvrir, jamais une base client.

- LaunchPad suffit pour prototyper et déployer un premier site ; au-delà de 2-3 sites
  clients actifs, comparer avec la migration production propre (Vercel + Neon + SASPay)
  souvent moins chère et sans plafond de déploys.

- Point de sortie défini dès le départ : date ou seuil de consommation où l'on migre au lieu
  d'upgrader.

## Présenter au client en FCFA

- Convertir au taux du jour, ajouter domaine et frais tiers, annoncer le récurrent mensuel
  et ce qui se passe si l'abonnement s'arrête (arrêt après 30 jours).

- Ne jamais vendre « site gratuit à vie » sur un plan d'essai.

- Un seul compte Free par utilisateur : créer plusieurs comptes pour regagner des tokens
  viole les CGU Biela et peut faire résilier tous les comptes liés. Jamais.

## Exemple concret

Exemple : devis boutique client : prototype builder LaunchPad un mois (≈ 29 $ convertis en
  FCFA) + domaine, puis production Vercel/Neon/SASPay ; le client voit le coût du
  prototype et le coût récurrent réel, séparés.

## Pièges à éviter

- Promettre un prix fixe sans mesurer la consommation de tokens.

- Oublier les coûts tiers non couverts par les tokens.

- Multiplier les comptes gratuits pour contourner les quotas.

## Critères d'acceptation

- [ ] Estimation tokens/heures/déploys écrite avant engagement.

- [ ] Plan choisi ou point de sortie daté.

- [ ] Coût client présenté en FCFA, récurrent et pièges inclus.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

