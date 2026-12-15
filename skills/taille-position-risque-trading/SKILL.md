---
name: taille-position-risque-trading
description: "Calcule la taille d'une position CFD forex indices ou matières premières pour risquer au maximum 0,5 % du capital selon la distance au stop-loss, la valeur du point et la devise. Use when the user demande quelle taille, combien de lots ou d'unités, ou vérifie qu'un trade respecte son risque. Not for choisir le sens du trade."
---

# Taille de position selon le risque (0,5 %)

## Formule
Risque en argent = capital × 0,5 % maximum.
Taille = risque en argent ÷ (distance entrée→SL × valeur d'un point par unité).
La distance au SL décide de la taille, jamais l'inverse. On ne rapproche pas un SL
pour pouvoir prendre une plus grosse taille.

## Étapes
1. Capital de référence : equity actuel, pas le dépôt initial ni un objectif.
2. Risque maximal en argent : capital × 0,005. Exemple : 200 000 FCFA → 1 000 FCFA.
   Exemple : 500 € → 2,50 €. Les exemples sont arithmétiques, pas des conseils de dépôt.
3. Distance au SL en points, mesurée sur le graphique, spread inclus.
4. Valeur du point pour l'actif et la taille unitaire chez le courtier, dans la
   devise du compte ; convertir si l'actif cote dans une autre devise.
5. Taille = risque ÷ (distance × valeur du point). Arrondir vers le bas, toujours.
6. Vérifier la taille minimale du courtier : si le minimum risque déjà plus que
   0,5 %, le trade est impossible à ce SL — renoncer ou élargir le cadre, pas le risque.
7. Vérifier la marge requise et la marge libre après ouverture.
8. Contrôler le risque cumulé avec les positions ouvertes : plafond 1 % du jour.

## Erreurs fréquentes
- Confondre levier et risque : le levier fixe la marge, le SL fixe la perte.
- Oublier le spread dans la distance effective, surtout sur indices et matières premières.
- Utiliser la valeur du point d'un autre actif ou d'une autre taille de contrat.
- Arrondir la taille vers le haut « pour que ça vaille le coup ».
- Recalculer après une perte pour « récupérer » : la taille suit le capital actuel, à la baisse.

## Sortie
Capital, risque en argent, distance SL, valeur du point, taille calculée et arrondie,
perte si SL touché, gain si TP touché, ratio. Si un paramètre est inconnu, le dire
et ne pas inventer la valeur du point du courtier.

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
