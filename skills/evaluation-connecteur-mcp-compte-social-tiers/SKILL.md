---
name: evaluation-connecteur-mcp-compte-social-tiers
description: "Activer pour évaluer un connecteur MCP tiers qui donne à un agent IA accès à un compte social (Instagram, Facebook, TikTok, Telegram) via un SaaS d'automatisation type ChatPlace ou ManyChat : partenaire officiel ou non, portée des données, clé API, coût réel, conformité messagerie. Ne pas activer pour concevoir le mot-clé ressource lui-même (linkmagnet-commentaire-ressource-officiel), ni pour l'alternative manuelle, ni pour auditer un serveur MCP générique sans compte social (mcp-security-audit)."
---

# Évaluer un connecteur MCP tiers branché sur un compte social

## Le principe
Un connecteur MCP social n'est pas un simple outil de lecture :
c'est une délégation d'action. L'agent peut voir abonnés,
conversations et publications, et souvent créer ou activer des
automatisations qui envoient des messages au nom du compte.
On évalue donc trois couches séparément : le SaaS, le
connecteur, et l'agent qui le pilote. Une couche propre ne
rend pas les autres sûres.

## Couche 1 : le SaaS d'automatisation
- Statut partenaire : revendiqué par le vendeur ou vérifiable
  dans un annuaire officiel de la plateforme ? Distinguer
  « partenaire business » marketing et app review approuvée
  pour l'API de messagerie.
- Connexion : OAuth sur la page officielle de la plateforme,
  jamais mot de passe tapé dans un formulaire tiers. Compte
  professionnel exigé ou non, page liée exigée ou non.
- Coût réel complet : plan gratuit et ses plafonds (contacts
  actifs, branding imposé), plan qui débloque le MCP, plan
  qui débloque l'agent IA de réponse, comptes supplémentaires,
  crédits IA par réponse. Un essai « gratuit » qui exige une
  carte est un abonnement en attente, pas un cadeau ; noter
  la durée, le prix après essai et la date d'annulation.
- Lien de parrainage : il rémunère celui qui le diffuse ;
  l'essai prolongé ne change ni le prix ni les risques.

## Couche 2 : le connecteur MCP
- Serveur officiel du SaaS (domaine du vendeur) ou tiers ?
  Authentification par clé API créée dans le SaaS, révocable,
  ou OAuth ? Une clé copiée dans un client IA vaut accès
  tant qu'elle n'est pas révoquée : jamais dans un chat.
- Portée réelle des outils exposés : lecture seule ou écriture ?
  Créer/activer une automatisation, répondre en DM, exporter
  une liste d'abonnés, modifier la base de connaissance de
  l'agent de réponse sont des actions, pas de la lecture.
- Plan payant requis des deux côtés : SaaS et client IA
  (connecteurs personnalisés souvent réservés aux plans payants).
- Limites de débit par plan, journal d'actions visible ou non,
  possibilité de désactiver outil par outil.

## Couche 3 : l'agent qui pilote
- Un agent qui peut activer un funnel peut aussi l'activer
  faux : mauvais mot-clé, lien cassé, prix inventé, promesse
  non tenue. Exiger brouillon d'abord, activation après
  validation humaine du texte exact.
- Mémoire globale du SaaS : conversations, interactions et
  métriques accumulées servent à entraîner les réponses.
  C'est une copie durable de l'activité du compte chez un
  tiers ; le dire avant connexion, pas après.
- Données des abonnés : DM, commentaires, achats éventuels.
  L'agent qui les lit peut les restituer dans un chat ;
  jamais de données clients sensibles dans ce circuit.

## Conformité messagerie, à vérifier à chaque fois
- La personne écrit en premier ; fenêtre standard de réponse
  limitée (24 h sur Instagram pour la plupart des actions).
- Un commentaire donne droit à une réponse privée unique,
  dans un délai limité (7 jours) ; la suite exige que la
  personne réponde. Un lien dans le premier message
  automatisé est un motif fréquent de restriction signalé
  par les vendeurs eux-mêmes : préférer un bouton, la
  ressource après réponse de la personne.
- Pas de DM de masse, pas de message aux nouveaux abonnés
  qui n'ont rien demandé, pas de faux engagement.
- Divulguer l'automatisation quand la loi ou la plateforme
  l'exige, et toujours offrir un chemin vers un humain.
- Partenaire officiel ne veut pas dire compte immunisé :
  contenu, fréquence et plaintes restent sanctionnables.

## Décision
Brancher seulement si les trois couches passent, sur un
compte dont la perte serait supportable d'abord, jamais
d'emblée sur le compte principal ni sur un compte client
sans accord explicite nommant le compte et les textes.
Sinon : garder l'analyse de niche, les idées et les
brouillons côté agent déjà délégué, et l'envoi en manuel
ou via les fonctions natives de la plateforme.
