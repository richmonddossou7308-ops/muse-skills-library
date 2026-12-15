# PixVerse — API, CLI, MCP, installation locale (vérifié 13 déc. 2026)

## Verdict installation locale
- Aucun poids public, aucun code d'inférence, aucune licence open
  source du modèle dans les sources officielles.
- PixVerse est un SaaS cloud propriétaire : navigateur, API, clients.
- Rien à exécuter localement côté modèle, CPU ou GPU indifférent.
- Seuls clients MIT éventuels : code client, jamais le modèle.

## API officielle
- Base production : https://app-api.pixverse.ai
- Exemples : POST /openapi/v2/video/text/generate,
  /video/img/generate, /video/transition/generate,
  /video/lip_sync/generate.
- Auth : en-tête API-KEY créé sur platform.pixverse.ai, plus
  Ai-trace-id UUID v4 nouveau à chaque requête. Jamais clé dans URL.
- Asynchrone : video_id retourné, statut interrogé toutes les 3 à 5 s
  ou webhooks HTTPS signés HMAC-SHA256, réponse 200 corps ok.
- Concurrence selon plan, valeur chiffrée non publiée, erreur 500044.
- Crédits API séparés des crédits Web, aucun transfert entre soldes.
- Aucun quota gratuit API garanti documenté ; promotions éventuelles
  non vérifiables sans compte, ne jamais les promettre.

## Tarifs API officiels
- Référence : 225 crédits = 1 USD.
- V6 720p : 9 crédits/s sans audio, 12 avec audio.
- C1 720p : 10 sans audio, 13 avec audio.
- V6 Max 720p : 11 sans audio, 15 avec audio.
- V5.6 5 s 720p : 45 crédits sans audio, 90 avec audio.
- Lip-sync : 4 crédits par seconde d'audio.
- Clip V6 720p 5 s : environ 0,20 USD sans audio, 0,27 USD avec.

## CLI et MCP officiels
- CLI officielle npm pixverse, Node 22.12 minimum, licence MIT,
  OAuth device flow, token 30 jours.
- CLI réservée aux utilisateurs abonnés, crédits du compte consommés,
  modèles tiers hébergés aussi exposés, rien de local.
- MCP officiel distant documenté dans le dépôt enterprise, clé API
  requise ; URL imprimée avec coquille probable, à confirmer avant usage.
- Ancien dépôt PixVerse-MCP absent de l'organisation consultée,
  statut non vérifiable officiellement.
- Aucun SDK officiel distinct Python/JS trouvé dans l'organisation.

## Décision pour cet utilisateur
- Budget zéro : ne pas activer API, CLI ni MCP, tous exigent compte
  et crédits ou abonnement.
- Si budget un jour accordé : comparer coût par clip API ci-dessus
  avec Standard Web et avec la chaîne gratuite sans filigrane.
- Ne jamais stocker de clé dans un fichier du workspace ou un prompt.
- Growth Studio Marketing Hub est une API distincte, pas l'API vidéo.

## Règles non négociables (utilisateur)
- Aucun compte, clé, paiement sans accord explicite.
- Aucun contournement de quota, aucun multi-compte.
- Consentement documenté pour visage, voix et lip-sync.

## Critères d'acceptation
- Verdict SaaS sans local cité avec preuves officielles.
- Coût par clip calculé avant toute activation payante.
