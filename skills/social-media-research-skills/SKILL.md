---
name: social-media-research-skills
description: Research public social data across 27+ platforms via the ScrapeCreators API — outlier posts, trend discovery, comment mining, transcript analysis, ad-library teardowns, competitor briefs. Requires a ScrapeCreators API key (SCRAPECREATORS_API_KEY); every request uses paid credits. Public data only, never private or logged-in data.
---

# Social Media Research Skills (pack)

Treize skills de ScrapeCreators (MIT) qui transforment un agent IA en assistant de recherche sur les réseaux sociaux. Chaque skill répond à une question business sur des données publiques et se termine par un livrable (tableau d'outliers, brief, rapport, liste de prospects, swipe file) — pas du JSON brut.

## Contenu du pack (13 skills)

| Skill | Rôle |
|---|---|
| scrapecreators-api | Couche données : route une demande vers le bon endpoint ScrapeCreators (27+ plateformes : TikTok, Instagram, YouTube, LinkedIn, Facebook, X, Reddit, Threads, Bluesky, Pinterest, Snapchat, Twitch, Kick, TikTok Shop, Google, link-in-bio) |
| outlier-post-finder | Posts/reels/shorts qui dépassent la baseline d'un créateur, avec tableau d'outliers et hooks réutilisables |
| trend-discovery | Sujets, hashtags, sons, posts et formats tendance dans une niche, classés avec table de preuves |
| comment-mining | Questions, objections, douleurs et langage exact de l'audience (rapport voix-du-client) |
| transcript-intelligence | Analyse de transcriptions vidéo : résumés, hooks, affirmations, citations, atomes de contenu |
| ad-library-teardown | Pubs actives dans les bibliothèques Meta, Google et LinkedIn : hooks, offres, CTA, transcriptions |
| competitor-social-research | Compare les stratégies sociales des concurrents (piliers, lacunes, recommandations) |
| creator-profile-teardown | Analyse du profil d'un créateur |
| influencer-prospecting | Liste de prospects influenceurs scorés |
| audience-research | Recherche d'audience |
| social-listening-brief | Brief d'écoute sociale |
| product-demand-research | Recherche de demande produit |
| content-repurposing | Découper un contenu en atomes réutilisables |

## Prérequis

- Clé API ScrapeCreators (`SCRAPECREATORS_API_KEY`, à obtenir sur scrapecreators.com). Sans clé, les skills sont inertes : chaque workflow extrait des données publiques via l'API.
- Chaque requête consomme des crédits payants. Ne rien lancer sans l'accord explicite de l'utilisateur.
- Données publiques uniquement : aucune donnée privée ou connectée, aucune coordonnée privée inventée.

## Utilisation

Ouvrir la sous-skill correspondant à la question (par exemple `outlier-post-finder` pour trouver ce qui décolle chez un créateur, `trend-discovery` pour une niche). Chaque sous-skill est un dossier avec son propre `SKILL.md` dans ce dossier.
