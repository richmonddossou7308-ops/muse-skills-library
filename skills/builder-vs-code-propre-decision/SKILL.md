---
name: builder-vs-code-propre-decision
description: "Use when: deciding between an AI app builder and hand-written code for a project — prototype speed vs production control, token economics, data/payment criticality, exit path. Not for: choosing a JS framework, estimating agency quotes, or migrating code already exported."
---

# Builder IA ou code propre : la décision

Le builder et le code propre ne s'opposent pas : le builder sert à prouver
vite, le code propre sert à durer. L'erreur coûteuse est de lancer en
production (vrais clients, vrai argent) une app de builder jamais relue, ou
de coder à la main pendant des semaines une idée qui aurait pu être testée
en un jour.

## Le builder gagne quand
- **Validation d'idée** : montrer un écran réel à un client, tester une
  offre, obtenir un oui avant d'investir.
- **Site vitrine / landing / portfolio** : contenu surtout statique, un
  appel à l'action, peu de règles métier.
- **Prototype d'app** : parcours cliquable pour valider les écrans avant le
  développement mobile ou SaaS.
- **Délai très court** : événement, campagne, concours — livrer cette semaine
  prime sur l'architecture parfaite.
- **Budget tokens maîtrisé** : prompt complet préparé, écran témoin validé,
  corrections chirurgicales (voir les skills builder-prompt-*).

## Le code propre gagne quand
- **Argent réel** : paiements, soldes, inscriptions payantes — la
  vérification serveur, les webhooks et les journaux doivent être relus et
  testés, pas seulement générés.
- **Données sensibles** : clients, élèves, santé, documents — isolation par
  utilisateur prouvée, sauvegardes, export, conformité.
- **Règles métier fines** : prix dégressifs, stocks, créneaux verrouillés,
  rôles complexes ; le builder les approxime, le code les garantit.
- **Durée de vie longue** : l'app doit vivre des années, être reprise par
  d'autres développeurs, passer des audits.
- **Performance et fluidité exigées** : premier écran qui vend, défilement
  fluide mesuré, zéro débordement sur tous les appareils — vérifiables au
  pixel en code propre.
- **Économie** : les tokens d'un builder payant (ex. Biela LaunchPad
  29 $/mois, packs de tokens) dépassent vite le coût d'un hébergement
  classique pour un projet stable qui change peu.

## La voie hybride, souvent la meilleure
1. Prototype builder avec prompt complet et Brand Kit, écran par écran.
2. Validation par le client sur téléphone réel.
3. Export du code vers GitHub dès que le parcours est validé.
4. Reprise en code propre : relire auth, données, paiement ; réécrire ce
   qui est fragile ; garder les écrans validés comme référence visuelle.
5. Déploiement maîtrisé (Vercel ou équivalent) avec base permanente
   (Neon/Supabase), paiement local (SASPay/Flutterwave), sauvegardes.

C'est le trajet des projets réels de l'utilisateur : [boulangerie] et le
concours d'éloquence vivent en code propre (Next.js, base permanente,
SASPay) parce qu'ils encaissent et durent ; un builder y aurait servi au
mieux de maquette initiale.

## Questions de décision en 2 minutes
- Si l'app tombe ou perd des données, qui perd quoi ? (rien = builder ;
  argent/clients = code propre)
- Combien de mois doit-elle vivre ? (semaines = builder ; années = code)
- Qui la maintiendra dans 6 mois, et avec quel accès au code ?
- Le plan builder inclut-il le déploiement et l'export dont on a besoin,
  ou faudra-t-il payer pour sortir ? (Biela Free : aucun déploiement,
  tokens non rechargeables — vérifier la page pricing à jour)
- Le paiement local (Mobile Money) est-il réellement branchable, ou
  seulement promis par l'interface générée ?

Répondre honnêtement à ces cinq questions tranche la plupart des cas sans
débat d'outil.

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
