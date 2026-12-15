# Nuvio Automation — Automatisation métier WhatsApp + IA

Source : compte Instagram @nuvio.on — « Nuvio | Processos, Pessoas e sistemas », Brésil, 2 675 abonnés, 209 posts (lus déc. 2026). Bio : « Software sob medida e automação com IA / Integramos processos para sua empresa ganhar eficiência ». Site : nuviocyber.com. Tout est en portugais, contexte Brésil (Pix, WhatsApp).

Utilise cette skill quand l'utilisateur (ou un de ses clients) perd des ventes ou des encaissements à cause de relances manuelles, de tableurs et de délais oubliés, et veut un système qui relance, encaisse et suit les statuts tout seul.

## La méthode Nuvio

Un métier, une douleur chiffrée, une démo. Chaque reel suit la même structure : un client concret, un montant bloqué, une date limite, puis le portail qui résout tout. Exemples lus : réparateur de téléphones (17 appareils prêts, R$ 8 900 bloqués), immobilier (client de 22 h parti chez un concurrent), école (39 réinscriptions, remise 15 % avant le 15/12), garage, gestion locative (42 reajustes), cuisines sur mesure (devis WhatsApp → CRM → contrat), extincteurs (112 recharges avant le 31/12).

## Étapes

1. **Cartographier le processus et les fuites.** Liste les étapes manuelles (devis, relance, encaissement, suivi) et chiffre chaque fuite : montant bloqué, nombre de dossiers en retard, délai moyen.
2. **Choisir les déclencheurs.** Échéance qui approche, statut qui passe à « prêt », relance sans réponse depuis X jours, paiement non reçu.
3. **Brancher la stack.** Node.js + OpenAI + API WhatsApp, avec un portail/CRM qui centralise les statuts. Contrats digitaux envoyés via WhatsApp.
4. **Automatiser relance + paiement + suivi.** Message WhatsApp automatique au bon moment, lien de paiement, mise à jour du statut dès que le client répond ou paie.
5. **Mesurer les montants débloqués.** Compare avant/après : montants récupérés, délais raccourcis, dossiers oubliés à zéro.

## Contenu éditorial (optionnel)

Pour prospecter comme Nuvio : un carrousel d'actualité IA/tech traduite en leçon de gestion, qui finit par une leçon business + un appel à commenter un mot-clé pour recevoir une checklist en DM.

## Limites — ne pas inventer

- Pix est un paiement brésilien : il n'existe pas au Bénin. Adapter avec Mobile Money ou le moyen de paiement local du client.
- Ne pas inventer de tarifs, de délais légaux (INPI, Anatel) ni de résultats clients.
- Ne pas promettre la conformité LGPD/RGPD sans vérification.
- Engagement observé très faible (0 à 28 likes) : c'est une vitrine de prospection, pas une recette de communauté.

## Connecteurs utiles

- Cherche un connecteur WhatsApp / CRM avec `muse.connector_search` avant de promettre une intégration.
- Si rien ne convient, construis un connecteur avec la skill `custom_connector_setup`.
