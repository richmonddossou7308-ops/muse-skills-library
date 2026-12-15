---
name: audit-compte-trading-lecture-seule
description: "Audite un compte de trading Capital.com ou CFD en lecture seule avant toute décision : solde, marge, positions, SL TP posés, exposition, corrélations, perte du jour, frais et historique. Use when the user demande où en est son compte, avant une session, après une perte ou avant de déposer. Not for passer, modifier ou fermer un ordre."
---

# Audit compte trading en lecture seule

## Principe
Regarder avant d'agir, et ne rien modifier pendant l'audit. L'audit produit des
faits datés, pas des opinions sur la direction du marché.

## Données à relever (avec date et heure)
1. Solde, capital (equity), marge utilisée et marge libre.
2. Chaque position ouverte : actif, sens, taille, prix d'entrée, prix actuel,
   SL posé oui/non et niveau, TP posé oui/non et niveau, résultat latent.
3. Risque restant par position : distance au SL × valeur du point, en devise et
   en pourcentage du capital. Une position sans SL est signalée en premier.
4. Exposition totale et corrélations : deux positions sur des actifs qui bougent
   ensemble comptent presque comme une seule position doublée.
5. Résultat du jour et de la semaine, frais payés : spread, financement overnight,
   commissions, conversions de devise.
6. Historique récent : nombre de trades, respect des limites 0,5 % / 1 % / 2 positions,
   trades sans SL, renforcements perdants éventuels.
7. Dépôts et retraits : distinguer performance de trading et apports d'argent.

## Signaux d'alerte à remonter tels quels
- Position sans stop-loss, ou SL éloigné après coup pour « laisser respirer ».
- Risque cumulé des positions ouvertes supérieur à 1 % du capital.
- Marge libre faible : risque d'appel de marge et de clôture forcée par le courtier.
- Frais de financement qui mangent le TP visé sur une position gardée longtemps.
- Série de trades de plus en plus gros après des pertes (martingale déguisée).

## Sortie
Tableau des positions avec risque chiffré, totaux, écarts aux règles durables,
et une seule recommandation d'audit : conforme, à corriger, ou session interdite.
Aucune fermeture, modification ou ouverture pendant l'audit : toute action passe
ensuite par validation humaine explicite.

## Garde-fous non négociables (contexte durable)
- Compte réel visé : Capital.com, CFD avec levier = risque de perte du capital engagé, parfois rapide.
- Risque maximum 0,5 % du capital par trade ; perte maximale 1 % par jour, puis arrêt jusqu'au lendemain.
- Stop-loss obligatoire avant toute entrée ; aucun trade sans SL et TP écrits.
- Maximum 2 positions ouvertes simultanément, corrélations comprises.
- Aucune martingale, aucun renforcement d'une position perdante, aucun « rattrapage ».
- Aucun trade autonome : validation humaine explicite du trade, de la taille, du SL et du TP, à chaque fois.
- Aucune promesse de profit, aucun signal présenté comme sûr ; l'incertitude est dite plainement.
- Audit en lecture seule d'abord : regarder, mesurer, journaliser avant d'agir.

## Checklist de sortie
- [ ] Faits datés et chiffrés, aucune valeur inventée ni arrondie dans le mauvais sens.
- [ ] Limites 0,5 % par trade, 1 % par jour et 2 positions vérifiées explicitement.
- [ ] SL et TP écrits, ou absence signalée comme bloquante.
- [ ] Inconnues nommées comme inconnues, avec la source qui peut les trancher.
- [ ] Aucune promesse de profit, aucun signal présenté comme sûr.
- [ ] Validation humaine explicite demandée avant toute action sur le compte réel.
- [ ] Résultat consigné au journal, y compris si la décision est de ne pas trader.
- [ ] Prochaine étape unique et datée, compatible avec les études et le repos.

## Erreurs à éviter
- Décider sous émotion, fatigue ou pression d'un vendeur de signaux.
- Confondre un gain passé, le sien ou celui d'un autre, avec une probabilité future.
- Augmenter la taille après un gain comme après une perte, hors règle écrite.
- Garder une position perdante en espérant un retour, au-delà du SL prévu.
- Négliger spread, financement overnight et conversion dans le résultat net.
- Trader un actif dont on ne connaît ni la valeur du point ni les horaires.
- Laisser une position ouverte sans savoir quand elle sera regardée à nouveau.
- Sacrifier un cours, un TP ou une nuit de sommeil pour surveiller un graphique.
- Présenter une incertitude comme une certitude pour rassurer ou convaincre.
- Oublier que ne pas trader préserve le capital et reste une décision complète.
