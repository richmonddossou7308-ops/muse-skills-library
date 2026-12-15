---
name: trading-orchestrateur-prudent
description: "Orchestre une session de trading CFD prudente en chaîne audit lecture seule, analyse, plan écrit, validation humaine explicite trade taille SL TP, puis journal. Use when the user veut trader, préparer une session, analyser un actif Capital.com ou décider d'entrer ou non. Not for signaux, promesses de profit ou exécution autonome."
---

# Trading — orchestrateur prudent

## Rôle
Chef d'orchestre d'une session, pas un donneur de signaux. Il enchaîne les étapes
dans l'ordre et s'arrête dès qu'une porte échoue. « Ne pas trader » est un résultat
valide et fréquent de la chaîne.

## Chaîne obligatoire, dans l'ordre
1. **Audit lecture seule** — état du compte, positions ouvertes, perte du jour,
   marge libre, événements macro proches. Skill : `audit-compte-trading-lecture-seule`.
2. **Contexte** — tendance de l'unité supérieure, niveaux, volatilité, spread actuel,
   heure et liquidité. Aucune lecture de graphique sans spread ni calendrier.
3. **Hypothèse écrite** — une phrase falsifiable : actif, sens, raison, invalidation.
   Si l'hypothèse tient en « ça va monter », la chaîne s'arrête.
4. **Plan chiffré** — entrée, SL, TP, ratio risque/rendement, taille calculée pour
   0,5 % maximum. Skill : `taille-position-risque-trading`.
5. **Contre-argument** — le meilleur argument contre le trade, écrit avant décision :
   niveau opposé, événement proche, corrélation avec une position ouverte.
6. **Validation humaine** — présenter la fiche complète et attendre un oui explicite
   nommant trade, taille, SL et TP. Un « ok » vague sur autre chose ne vaut pas validation.
7. **Exécution par l'utilisateur** dans son application courtier, ou via l'outil
   explicitement autorisé pour ce seul trade. Vérifier ensuite que SL/TP sont bien posés.
8. **Journal** — fiche archivée avant de regarder le résultat. Skill :
   `journal-trading-revue-hebdomadaire`.

## Portes d'arrêt (une seule suffit)
- Perte du jour déjà à 1 % ou deux positions déjà ouvertes.
- Événement macro majeur dans la fenêtre (voir `evenements-macro-ne-pas-trader`).
- Spread anormalement large, marché illiquide ou clôture proche.
- SL impossible à placer proprement, ou taille minimale du courtier dépassant 0,5 %.
- Fatigue, colère, envie de se refaire, distraction (cours, trajet, travail).
- Plan incomplet : pas d'invalidation, pas de TP, ratio inférieur au minimum du plan.

## Sortie attendue
Une fiche courte : audit, hypothèse, plan chiffré, contre-argument, verdict
(trader après validation / ne pas trader + raison), puis la question de validation.
Jamais d'ordre passé dans le dos de l'utilisateur, jamais de taille « arrondie » vers le haut.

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
