---
name: builder-free-trial-prompt-prep
description: "Use when: preparing a complete trial plan before opening a free AI-builder account whose credits never refill (e.g. Biela Free 1M tokens once, 1h workspace, no deployment) — prompt ready, assets ready, test script, exit criteria. Not for: creating accounts for the user, evading quotas with multiple accounts, or paid-plan negotiation."
---

# Préparer un essai gratuit non rechargeable

Certains plans gratuits de builders ne se rechargent jamais : exemple
documenté le 12 déc. 2026, Biela Free = 1M de tokens une seule fois, 1 heure
de workspace, 3 projets, aucun déploiement, 1 marque. Ouvrir le compte
« pour voir » et improviser brûle l'essai en écrans génériques. L'essai se
prépare comme un tournage : tout est prêt avant d'appuyer sur le bouton.

## Avant d'ouvrir le compte (hors builder, gratuit)
1. **Un seul objectif d'essai** : prouver qu'un type d'app précis sort
   correctement (ex. boutique FCFA + WhatsApp), pas « tout tester ».
2. **Prompt complet rédigé** selon builder-prompt-anatomy-spec-complete,
   relu, avec écran témoin en première génération.
3. **Brand Kit prêt** : hex, polices libres, logo en variantes, ton
   (builder-brand-kit-applied) — à coller, pas à inventer sur place.
4. **Contenu réel prêt** : produits, prix en FCFA, textes, photos légères
   redimensionnées ; aucun contenu à chercher pendant l'heure de workspace.
5. **Prompts de suivi pré-écrits** : les 3-5 corrections probables
   (devise, débordement mobile, retour manquant, données fictives) au
   format chirurgical de builder-followup-correction-prompts.
6. **Script de test** : les vérifications d'acceptation numérotées, à
   dérouler sur téléphone et bureau avant la fin de l'essai.
7. **Critères de sortie** : à quoi ressemble un essai réussi (écrans
   validés, code exportable, paiement local branchable) et un échec
   (données codées en dur, pas d'export, quotas médias bloquants).

## Pendant l'essai : discipline tokens
- Générer l'écran témoin seul, valider, puis enchaîner écran par écran ;
  jamais « génère toute l'app » en une demande.
- Ne pas générer d'images/vidéos d'essai : les quotas médias sont les plus
  rares (1 vidéo/mois même en payant chez Biela) ; utiliser photos réelles
  et visuels locaux pendant l'essai.
- Un changement par prompt de correction, écrans validés protégés nommément.
- Noter chaque génération : prompt envoyé, résultat, tokens restants si
  affichés ; ce journal vaut de l'or si on passe en payant ou en code propre.
- Exporter/pousser vers GitHub dès qu'un parcours est validé, avant
  d'épuiser les tokens : le code exporté survit à l'essai.

## Après l'essai : décider avec des faits
- Réussi et projet court : envisager le plan payant en connaissance des
  quotas réels (tokens, déploys, images/vidéo, marques, stockage) lus sur
  la page pricing à jour — jamais sur une page de comparaison tierce.
- Réussi et projet durable/encaissant : exporter et reprendre en code
  propre (builder-vs-code-propre-decision) plutôt que payer des tokens
  indéfiniment.
- Échoué : le journal d'essai dit pourquoi (structure, données, paiement,
  quotas) ; ne pas rouvrir un second compte pour contourner les limites —
  changer d'outil ou de méthode.

## Règle de compte
L'ouverture du compte, le mot de passe et tout paiement appartiennent à
l'utilisateur. Préparer les prompts et le plan ne requiert aucun identifiant ;
ne jamais demander ni saisir de clé secrète dans le builder ou le chat.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
