# Jeux promo pour commerce local (Bénin) — roue, quiz, mémoire

Un jeu promo local (roue de la fortune, quiz, mémoire) attire et fait connaître une boutique — à condition que les lots soient réels, les règles affichées et la récupération simple par WhatsApp. Aucun faux gain, aucune mise d'argent.

## Quand l'utiliser

Use when creating an ethical promotional mini-game for a local Benin business: prize wheel, quiz or memory game with real disclosed prizes, WhatsApp redemption and no gambling or fake wins. Not for betting, lotteries with paid entry, or invented prizes.

## Méthode

1. Partir de l'offre réelle du commerçant : lots existants, quantités, dates, conditions — écrits avant de coder, validés par le commerçant.
2. Afficher les règles avant de jouer : lot, chance ou condition de gain, limite par personne/jour, date de fin, où récupérer.
3. Roue : segments = lots réels + 'rejouer/merci' ; probabilités réglées selon le stock, jamais un gros lot affiché mais impossible à gagner.
4. Quiz : questions sur la boutique/produits, score seuil pour le lot, réponses vérifiables ; mémoire : paires de produits, temps ou coups limités.
5. Aucune mise, aucun achat requis pour jouer sauf si c'est dit clairement et légal ; jamais présenté comme un jeu d'argent.
6. Code de retrait unique par gain (généré, daté, à usage unique) à présenter en boutique ou envoyer par WhatsApp au numéro officiel du commerce.
7. Anti-abus proportionné : limite par appareil/jour, codes non devinables, registre des gains pour le commerçant (simple tableur exportable).
8. Design aux couleurs de la boutique, produits réels en images, français clair (et langue locale si le commerçant le demande).
9. Léger et rapide sur 3G : le jeu s'ouvre depuis un lien WhatsApp/Facebook ou un QR code en boutique, sans installation.
10. Fin de campagne propre : page 'campagne terminée', codes expirés refusés poliment, bilan chiffré pour le commerçant (joueurs, gains, retraits).
11. Ne jamais promettre ce que le commerçant n'a pas validé : prix, lots, dates relus avec lui avant lancement.
12. Tester le parcours complet avec le commerçant : jouer, gagner, recevoir le code, le valider en boutique.

## Exemple — Structure d'une roue honnête

```text
Segments (stock réel) : -10% x50, boisson offerte x20,
  livraison offerte x10, merci/rejouer (reste)
Règles affichées : 1 jeu/jour/personne, fin le JJ/MM,
  retrait en boutique avec code, non cumulable
```

## Pièges fréquents

- Gros lot affiché mais probabilité zéro : tromperie, confiance détruite.
- Codes de retrait devinables ou réutilisables à l'infini.
- Règles cachées : le client découvre les conditions après avoir 'gagné'.
- Jeu qui exige un paiement ou ressemble à un pari.
- Lancer sans valider lots/dates avec le commerçant.

## Critères de validation (QA)

- [ ] Lots, quantités et dates validés par écrit par le commerçant.
- [ ] Règles visibles avant de jouer, probabilités cohérentes avec le stock.
- [ ] Code unique testé de bout en bout jusqu'au retrait en boutique.
- [ ] Limite par personne/jour effective, registre des gains exportable.
- [ ] Ouverture rapide depuis WhatsApp/QR sur connexion lente.

## Livrable attendu

Un résultat jouable/testable accompagné des mesures de la section QA, des paramètres choisis et de leurs raisons. Signaler honnêtement ce qui n'a pas pu être testé (appareil, réseau, navigateur) plutôt que de l'affirmer.

## Journal de réglage à tenir

- Noter chaque paramètre modifié, sa valeur avant/après et l'effet observé.
- Ne changer qu'un paramètre à la fois entre deux tests comparables.
- Conserver les captures ou mesures qui justifient le réglage final.
- Revenir en arrière si une mesure se dégrade, même si l'intuition dit le contraire.
- Dater les décisions pour pouvoir expliquer le choix plus tard.

## Avant de livrer

- Relire la demande initiale et cocher chaque exigence une par une.
- Tester le parcours complet depuis un état vierge (cache vidé, première visite).
- Vérifier le comportement en cas d'erreur : asset manquant, connexion coupée, écran tourné.
- Confirmer qu'aucun compte, paiement ou service externe n'est requis sans accord explicite.
- Résumer en quelques lignes : ce qui est fait, ce qui est mesuré, ce qui reste incertain.
- Le commerçant doit pouvoir expliquer le jeu en une phrase à un client.
- Prévoir le cas du lot épuisé : message clair, pas de gain fantôme.
- Garder une copie des règles affichées pendant toute la campagne.
