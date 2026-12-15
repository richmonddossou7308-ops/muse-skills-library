---
name: superCMO-skills
description: Generate end-to-end marketing campaigns from a product photo and a brief — UGC videos, ad videos, product photography and more. The agent extracts product details, selects AI image and video models, casts AI actors, and edits the content into finished assets. Requires API keys (see supercmo-setup); generations are paid per use, with a dry_run mode that shows the exact request and cost without calling the API.
---

# SuperCMO Skills (pack)

Open-source skills from SupercmoHQ (Apache-2.0) that turn an AI agent into a marketing production pipeline. Start from a product photo and a brief: the agent extracts the product details, selects the optimal AI image and video models, casts AI actors, and edits the generated content into finished, campaign-ready assets.

## Contenu du pack (23 skills)

| Skill | Rôle |
|---|---|
| analyzing-products | Analyse un lien e-commerce ou une photo : mécanique physique du produit, images de référence propres, brief créatif |
| analyzing-brand | Analyse la marque (site) pour le profil d'entreprise |
| analyzing-own-ads | Analyse ses propres pubs existantes |
| identifying-competitors | Identifie les concurrents |
| researching-competitor-ads | Analyse les pubs des concurrents (en cours, arrêtées, plus anciennes) |
| planning-campaigns | Découpe un brief de 60 s en plans (par ex. quatre plans de 15 s) |
| writing-ad-copy | Écrit les textes publicitaires |
| writing-video-prompts | Écrit les prompts de mouvement pour les clips vidéo |
| writing-video-scripts | Écrit les scripts vidéo |
| generating-storyboards | Génère les storyboards |
| generating-ai-actors | Caste un acteur IA distinct (identité réutilisable, même visage sur toute la campagne) |
| generating-images | Route le brief vers les meilleurs modèles d'image |
| generating-product-photos | Génère des photos produit |
| generating-image-ads | Génère des pubs image |
| generating-videos | Génère des vidéos |
| generating-ad-videos | Génère des vidéos publicitaires |
| generating-ugc-videos | Génère des vidéos UGC |
| generating-cartoon-videos | Génère des vidéos cartoon |
| generating-audio | Convertit les scripts en audio (aperçu des voix avant génération) |
| cloning-video-ads | Reprend une pub vidéo existante et la reconstruit avec le produit de l'utilisateur |
| adapting-formats | Adapte les formats (durées, ratios) |
| onboarding-user | Premier lancement : analyse le site, trouve les concurrents, crée le profil d'entreprise |
| supercmo-setup | Diagnostic des capacités, configuration des clés, configuration de la marque |

## Prérequis

- Clés API à configurer via la skill `supercmo-setup` (compte Kapso/SuperCMO). Sans clé, rien ne se génère.
- Les générations passent par des modèles IA payants à l'usage. Chaque génération supporte `dry_run` : la requête exacte et le coût, sans appel API.
- Ne jamais payer ni créer de compte sans l'accord explicite de l'utilisateur.

## Utilisation

Ouvrir la sous-skill correspondant à l'étape voulue (par exemple `generating-ugc-videos` pour une vidéo UGC, `analyzing-products` pour partir d'une photo produit). Chaque sous-skill est un dossier avec son propre `SKILL.md` dans ce dossier.
