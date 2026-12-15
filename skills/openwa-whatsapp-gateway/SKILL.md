# OpenWA — Ta propre passerelle API WhatsApp gratuite, auto-hébergée

Source : dépôt GitHub rmyndharis/OpenWA (Yudhi Armyndharis), README complet lu déc. 2026. 17 782 étoiles, 4 165 forks, licence MIT, gratuit.

**OpenWA n'est PAS l'API officielle de WhatsApp.** C'est une passerelle non officielle, maintenue par la communauté, qui se connecte via des clients rétro-ingénierés (`whatsapp-web.js` et `baileys`), pas via l'API Cloud officielle de Meta. Projet indépendant, non affilié à Meta ni à WhatsApp. Utilisation à tes propres risques.

Utilise cette skill pour envoyer et recevoir des messages WhatsApp par API, avec des webhooks et un serveur MCP pour les agents IA, en auto-hébergeant une passerelle open source gratuite — en connaissant et en acceptant le risque de bannissement du client non officiel.

## Ce que c'est

Une passerelle API WhatsApp auto-hébergée : on la déploie soi-même (Docker recommandé, Node.js 22, NestJS 11, TypeScript) et on connecte un numéro WhatsApp en scannant un QR code, comme WhatsApp Web. Un numéro = une « session » ; plusieurs sessions peuvent tourner sur une seule instance. Tableau de bord React, API REST complète, documentation Swagger interactive.

## Le démarrage

- Docker (recommandé) : `git clone` puis `docker compose -f docker-compose.dev.yml up -d`. Tableau de bord : http://localhost:2785 ; API : http://localhost:2785/api ; Swagger : http://localhost:2785/api/docs.
- Local : Node.js 22 LTS, `npm ci`, `npm run dev` (Linux x64/arm64, Ubuntu 22.04+, Debian 12+ ou RHEL 9+).
- Au premier démarrage, une clé API admin est générée (affichée une fois dans les logs, stockée dans `data/.api-key`).

## Les fonctionnalités

- Messages : texte, médias (images, vidéos, documents, audio), réactions emoji, modification de messages, envois en masse, accusés de livraison et de lecture.
- Groupes (créer, gérer, rejoindre par code d'invitation), contacts, étiquettes, Channels/Newsletter, gestion du profil, appels (événements, rejet automatique), proxy par session, limitation de débit, liste blanche d'IP, journal d'audit.
- Webhooks en temps réel (signature HMAC, filtres intelligents), clés API limitées par session et même par conversation (une clé ne voit que les groupes et contacts autorisés — utile pour donner à un agent IA l'accès à quelques conversations seulement).
- Infrastructure : SQLite (zéro configuration) ou PostgreSQL, Redis en option, stockage local ou S3/MinIO, plugins officiels (Chatwoot, Typebot), intégration n8n.

## Le serveur MCP (agents IA)

Désactivé par défaut. `MCP_ENABLED=true` monte un transport Streamable-HTTP sur `POST /mcp` : 27 outils en lecture seule par défaut, 58 outils si `MCP_READONLY=false` (envoi, réponses, groupes, modèles). Les appels passent par la même authentification et les mêmes limites que l'API REST. Le README conseille une clé dédiée, non-admin, limitée à une session, et de ne pas exposer `/mcp` sur l'internet public sans proxy d'authentification.

## La règle d'or du risque

- **Ne jamais brancher son numéro principal** (personnel ou professionnel). Utiliser un numéro dédié qu'on peut se permettre de perdre. Si c'est pour des clients payants, leur transmettre cette consigne.
- Chauffer un numéro neuf : quelques jours de comportement humain (messages avec des contacts enregistrés, un ou deux groupes, photo de profil — pas d'envoi massif le premier jour).
- Ne jamais envoyer un premier message en masse à des inconnus — c'est le moyen le plus sûr d'être restreint.
- Espacer les envois : quelques messages par minute par session, pas des milliers par heure.
- N'écrire qu'à des personnes qui s'y attendent (réponses, OTP, mises à jour de commande).
- Garder un plan B (SMS, e-mail ou API Cloud officielle) pour tout ce qui est critique.
- Un compte restreint ne peut pas être « dé-restreint » par OpenWA — il faut faire appel via les canaux de WhatsApp.
- Certains comptes ne peuvent plus lier un nouvel appareil (étape passkey ajoutée par WhatsApp, que ni l'un ni l'autre moteur n'implémente) — éviter de se déconnecter d'une session qui marche.
- Le premier message à un tout nouveau contact n'arrive parfois jamais (politique de confiance côté serveur WhatsApp).

## Les deux moteurs

- `whatsapp-web.js` (par défaut) : risque plus faible (vrai Chromium headless, ressemble à du trafic WhatsApp Web), mais ~300–500 Mo de RAM par session.
- `baileys` : risque plus élevé (protocole WebSocket multi-appareil, plus facile à détecter), mais ~30–80 Mo de RAM par session.
- Si la sécurité du compte prime, préférer `whatsapp-web.js`. Choix par `ENGINE_TYPE`.

## Application pour toi

- Un bot WhatsApp gratuit pour tes ventes : réponses auto (prix, disponibilité, horaires), confirmations de commande, rappels — sans abonnement mensuel.
- Le serveur MCP avec une clé limitée à quelques conversations (par exemple uniquement le groupe de vente).
- Webhooks + n8n : « nouveau message WhatsApp → réponse / notification / enregistrement », comme tes automatisations déjà en place.
- Gestion des groupes via API — utile pour ton groupe WhatsApp Muse AI et tes groupes de clients.
- Annonces de promos uniquement à des contacts qui s'y attendent.

## Limites

- Non approuvé pour les usages réglementés (santé, finance, messagerie commerciale à grande échelle, RGPD) — le README renvoie à l'API Cloud officielle de Meta, via son sponsor Wati (lien d'affiliation, tarifs non lus ici).
- Il faut un serveur qui tourne en continu (Docker, VPS) : ce n'est pas un service cloud clé en main. Seul coût : l'hébergement.
- Pas de support officiel WhatsApp : si WhatsApp change son protocole, les moteurs peuvent casser en attendant une mise à jour.
- Aucun taux de bannissement ni volume « sûr » garanti — ne pas présenter « quelques messages par minute » comme une limite officielle de WhatsApp.
- La date de la dernière mise à jour n'était pas visible dans la page lue — ne pas affirmer que le projet a été mis à jour à telle date.
