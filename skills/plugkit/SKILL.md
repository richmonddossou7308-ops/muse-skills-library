# PlugKit — Piloter tes réseaux sociaux depuis Claude

Source : plugkit.co et docs.plugkit.co, lus le 10 déc. 2026. PlugKit est une API et un serveur MCP hébergé qui donnent à ton assistant IA l'accès à tes comptes sociaux. Tu écris ce que tu veux en français, l'IA prépare, tu valides, PlugKit exécute.

Éditeur : Blanco AI Ltd, société enregistrée au Centre financier international de Dubaï (DIFC), fondée par Antoine Blanco.

## Brancher PlugKit à ton IA

1. **Crée ton compte PlugKit** sur plugkit.co/start, puis connecte ton Instagram ou ton TikTok. 7 jours gratuits, sans carte bancaire, 1 compte ; l'essai démarre quand tu connectes ton premier réseau.
2. **Branche PlugKit à Claude** : Paramètres → Connecteurs → Ajouter un connecteur personnalisé, puis colle cette adresse :
   `https://api.plugkit.co/mcp`
   Même adresse pour ChatGPT et Grok. Dans Claude Code : `claude mcp add -t http plugkit https://api.plugkit.co/mcp`, puis `/mcp` pour te connecter.
3. **Choisis tes droits** : `mcp:read` (lecture seule : consulter) ou `mcp:write` (publier et répondre). Les outils d'écriture sont cachés d'une session en lecture seule.
4. **Parle-lui** : « Monte ce rush », « Programme-la au meilleur moment », « Si quelqu'un commente VIRAL, envoie-lui le lien en DM ».

Authentification : OAuth 2.1 (gérée par le client) ou clé API `sk_…` en en-tête `Authorization: Bearer`. Ne jamais coller une clé dans une conversation : elle reste dans l'historique.

## Ce que PlugKit sait faire (103 outils, 3 workflows)

Serveur MCP unique en Streamable HTTP : `https://api.plugkit.co/mcp`, 103 outils, 3 workflows prêts : `publish` (diffuser un message sur les comptes éligibles, avec aperçu), `inbox` (synchroniser les messageries et montrer ce qui attend une réponse) et `report` (performances et suggestions).

- **Publier et programmer** : Instagram (feed, reels, stories), Page Facebook, TikTok, YouTube, X, LinkedIn (profil), Threads, Bluesky. Images avec légende (URL d'image publique), brouillon, programmé (`scheduledFor`) ou immédiat (`publishNow`).
- **Commentaires** : lire, répondre, masquer, supprimer. File d'engagement : ce qui attend une réponse, à marquer comme traité.
- **Boîte de réception unifiée** : DM Instagram, Messenger, WhatsApp, Telegram et X. Fenêtre de 24 heures de Meta respectée.
- **Automatisations** : commentaire → DM sur Instagram et Facebook (mot-clé déclencheur), messages groupés, séquences de relance.
- **Statistiques** : par compte et par post (vues, portée, likes, commentaires, partages, sauvegardes), meilleurs créneaux pour publier, top posts, évolution des abonnés. Historique 90 jours en Creator, 550 jours en Pro.
- **Reel Studio (bêta)** : monter un reel à partir d'une vidéo face caméra brute, en crédits, reels de 3 minutes maximum.
- **Recherche** : un mot-clé dans tout le compte (posts, conversations, comptes, médias, règles commentaire → DM, séquences, diffusions).

Instagram passe par l'API officielle de Meta avec Instagram Login (OAuth 2.0, jetons longue durée).

## Prix (plugkit.co, 10 déc. 2026)

- **Solo** : 25 $/mois ou 250 $/an (250 €/an sur la page française) — 1 compte connecté. Pour un créateur avec un seul compte.
- **Creator** : 49 $/mois ou 490 $/an (490 €/an sur la page française) — 5 comptes connectés. Pour un créateur ou une marque.
- **Pro** : 97 $/mois ou 970 $/an (970 €/an sur la page française) — 30 comptes, puis 3 $ par compte de 31 à 100 et 1,50 $ au-delà. Pour une agence ou plusieurs marques.
- 7 jours gratuits, résiliable à tout moment, sur tous les réseaux du forfait.
- Coûts en plus : les appels X sont refacturés au coût, sans marge (0,015 $ par post, plafond par défaut 20 $/mois), et les crédits vidéo de Reel Studio au-delà de ceux inclus. La synchro des DM X coûte jusqu'à 2 $ par synchro.

## Limites — à connaître

- **Pas de messagerie sur TikTok ni YouTube** : TikTok n'expose ni la messagerie ni les commentaires aux applications tierces.
- **Pas d'écoute sociale** (social listening) dans la documentation, pas de suite collaborative.
- Reel Studio est en bêta, payé en crédits, limité aux reels de 3 minutes.
- Le workflow `publish` montre un aperçu, mais ce n'est qu'une consigne au modèle, pas une barrière d'approbation imposée : **publier, envoyer un message et répondre à un commentaire sont des actions publiques et immédiates**.
- Le 6e compte est refusé sur Creator (5 maximum).

## Règle de sécurité — absolue

Ne jamais publier, programmer, répondre ou envoyer un DM sans la validation explicite de l'utilisateur sur le texte exact et le compte exact. C'est sa règle durable : aucune publication sans validation. Toujours montrer l'aperçu (texte, média, compte, heure) et attendre son « oui » avant d'exécuter.

## Pour l'utilisateur ([nom])

Ses comptes : Instagram @[compte] et Facebook ([nom] [nom]) — 2 comptes, donc le forfait Solo (1 compte) ne suffit pas : il faut Creator (5 comptes) pour les deux, ou commencer par l'essai gratuit de 7 jours sur un seul compte. Ses mécaniques déjà utilisées — mot-clé en commentaire → ressource en DM — sont exactement ce que PlugKit automatise.

Exemple type (page française) : « Monte ma vidéo, publie-la partout jeudi à 18 h et envoie le guide à ceux qui commentent GUIDE. » Résultat : vidéo coupée et sous-titrée, programmée jeudi 18 h, un DM part à chaque commentaire avec le mot-clé.

Témoignage affiché par PlugKit (non vérifié par Muse) : « Virage Prépa a multiplié ses leads par 5 en 20 jours. » Ne pas le présenter comme un résultat garanti.

## Connecteurs disponibles

Aucun connecteur Muse natif pour PlugKit : la connexion passe par le serveur MCP `https://api.plugkit.co/mcp` (OAuth 2.1 ou clé API `sk_…`). Voir la skill `blandine-claude-social-automation` pour la méthode complète (agents, planification du mois, mot-clé en commentaire → DM).
