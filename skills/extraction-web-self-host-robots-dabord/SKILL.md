---
name: extraction-web-self-host-robots-dabord
description: "Use when evaluating or wiring a self-hosted web extraction/crawling library that turns pages into clean Markdown or structured JSON for an LLM/RAG (browser automation, deep crawl, CSS/XPath/LLM extraction, optional Docker REST/MCP server): robots.txt and site ToS compliance, anti-bot stealth features to refuse, server exposure and SSRF/injection advisories, pinned versions, extraction without an LLM key first, and honest comparison with hosted scraping APIs. Not for building a one-off scraper for a named site (see universal-scraping-architect) and never for CAPTCHA bypass or evading bot detection."
---

# Extraction web self-host pour LLM : robots d'abord, jamais de stealth

## Principe
Une bibliothèque d'extraction self-host transforme des pages web en
Markdown propre ou en JSON structuré pour un LLM : navigateur automatisé,
crawl en profondeur, extraction par sélecteurs ou par modèle. Son avantage
réel face aux API hébergées : gratuit, sans clé, données qui restent chez
soi. Son risque réel : les mêmes outils savent contourner les protections
des sites, et leurs modes serveur ont un historique de failles. On
l'adopte comme un instrument de lecture respectueux, pas comme un
passe-muraille.

## Règles non négociables
- **robots.txt activé** : certaines bibliothèques le désactivent par
  défaut ; le forcer à vrai dans chaque configuration et le vérifier sur
  un site de test avant le premier crawl réel.
- **Aucun stealth** : navigateur indétectable, contournement anti-bot,
  proxies d'évasion, résolution de CAPTCHA sont refusés. Si un site bloque
  la lecture automatisée, on lit la page publique autrement ou on demande
  à l'utilisateur, on ne force pas.
- **Conditions du site et rythme** : délais entre requêtes, volume
  raisonnable, pas de crawl profond d'un site qui ne l'autorise pas, pas
  de données personnelles collectées au passage.
- **Serveur jamais exposé** : le mode Docker REST/MCP de ces outils a connu
  des advisories SSRF, injection JavaScript et exécution à distance. Token
  obligatoire, écoute locale uniquement, version épinglée récente,
  mises à jour de sécurité suivies. En cas de doute, bibliothèque locale
  sans serveur.

## Évaluation avant adoption
- **Licence et maturité** : licence permissive vérifiée dans le dépôt,
  activité réelle, et prudence si le projet est encore pré-1.0 : épingler
  la version exacte, ne jamais suivre « latest » en aveugle.
- **Extraction sans clé d'abord** : sélecteurs CSS/XPath et regex couvrent
  la plupart des besoins sans coût ni envoi de contenu à un fournisseur.
  L'extraction par LLM n'entre que si nécessaire, avec la clé propre de
  l'utilisateur saisie en formulaire sécurisé.
- **Poids d'installation** : navigateur Playwright et dépendances sont
  lourds ; installation isolée (venv ou conteneur), audit du code et accord
  explicite avant toute exécution, comme pour tout code tiers.
- **Offre cloud du même projet** : crédits gratuits et clé API hébergée
  relèvent des règles habituelles, compte propre et accord explicite ; le
  self-host reste la voie par défaut.
- **Comparaison honnête** : face aux API hébergées payantes et aux
  extracteurs locaux plus légers déjà installés, ne retenir l'outil que
  pour un manque prouvé : Markdown de qualité, crawl profond, sessions,
  captures. Sinon, zéro doublon.

## Usage type encadré
1. Définir la question et les pages exactes ; pas de crawl « au cas où ».
2. Configuration : robots activé, délais, user-agent identifiable, aucun
   mode furtif, extraction par sélecteurs.
3. Petit lot de test, contrôle humain des champs extraits, puis montée en
   volume seulement si le site le tolère.
4. Journaliser sources et dates ; les données extraites citent leur page
   d'origine, jamais présentées comme vérifiées au-delà de la source.
5. Arrêt immédiat au premier blocage ou 429 : on ne contourne pas, on
   espace ou on renonce.

## Pièges
- Laisser les défauts de la bibliothèque décider de l'éthique du crawl.
- Exposer le serveur d'extraction sur le réseau « juste pour tester ».
- Activer l'extraction LLM par défaut et envoyer des pages entières à un
  fournisseur sans nécessité.
- Confondre « techniquement lisible » et « autorisé à collecter ».
