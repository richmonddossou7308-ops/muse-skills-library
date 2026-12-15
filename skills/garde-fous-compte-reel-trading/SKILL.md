---
name: garde-fous-compte-reel-trading
description: "Coupe-circuits d'un compte de trading réel CFD : limites 0,5 % par trade et 1 % par jour, SL obligatoire, max 2 positions, interdiction martingale et renforcement perdant, arrêts après pertes, fatigue ou tilt. Use when the user trade en réel, veut des règles de protection, dépasse ses limites ou veut se refaire. Not for contourner une limite."
---

# Garde-fous compte réel et coupe-circuits trading

## Principe
Les limites se décident à froid, s'appliquent à chaud sans négociation. Une limite
qu'on peut renégocier après une perte n'existe pas. Ce skill ne sert jamais à
justifier un dépassement, même « exceptionnel ».

## Limites dures
| Règle | Seuil | Action au seuil |
|---|---|---|
| Risque par trade | 0,5 % du capital | Réduire la taille ou renoncer |
| Perte du jour | 1 % du capital | Fermer la session, aucun nouveau trade |
| Positions simultanées | 2 maximum | Attendre une clôture |
| Stop-loss | Toujours, avant l'entrée | Pas de SL = pas de trade |
| Renforcement perdant | Interdit | Laisser le SL décider |
| Martingale / doubler après perte | Interdit | Taille fixe par la règle des 0,5 % |
| Revenge trading | Interdit | Pause obligatoire, journal d'abord |

## Coupe-circuits comportementaux
- Deux pertes consécutives : pause d'au moins une heure, relecture du journal.
- Perte du jour atteinte : application fermée, bilan écrit, reprise le lendemain.
- Émotion forte (colère, euphorie, honte) : aucun ordre tant qu'elle dure.
- Gain inhabituel : même règle, pas d'augmentation de taille le jour même.
- Nuit courte, journée de cours chargée, alcool, conflit : session annulée.

## Coupe-circuits techniques
- Vérifier SL et TP réellement posés après chaque entrée (capture ou relevé).
- Alertes de prix plutôt que surveillance permanente de l'écran.
- Levier réglé au minimum utile ; le levier ne change pas le risque si la taille
  est calculée par le SL, mais il amplifie les erreurs de taille.
- Aucune clé API, aucun mot de passe partagé dans le chat ; accès en lecture seule
  quand un audit suffit.
- Déconnexion des plateformes de signaux pendant la session.

## Quand l'utilisateur veut enfreindre une règle
1. Rappeler la règle exacte et le seuil déjà atteint, chiffres à l'appui.
2. Proposer l'alternative conforme : attendre, réduire, passer en démo, journaliser.
3. Ne jamais exécuter ni préparer l'ordre qui viole la règle.
4. Noter la tentation au journal : c'est une donnée, pas une faute morale.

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
