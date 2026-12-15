# Cartographie brouillon — catégories de skills → outils locaux

Date : 12 déc. 2026 (groupe 4/4). Source : `~/workspace/skills-world-research/SKILLS-INDEX.md`
(9504 skills, 14 catégories). Machine vérifiée : Ubuntu 24.04.5 LTS x86_64, 4 cœurs,
7,8 Gio RAM (disponible observée 1,5–2,9 Gio selon les installations parallèles,
swap 1 Gio déjà ~400 Mio utilisés), disque 124 Go libres sur 150 Go.
« En cours » = installé par les groupes 1–3 sous `~/workspace/tools/` (venv-media,
venv-image, bin/ + venv-docs) : yt-dlp, faster-whisper, moviepy, pydub, opencv,
rembg, onnxruntime, pandoc, tesseract, exiftool, duckdb, etc. — à confirmer par
le registre consolidé du coordinateur, ce brouillon ne les a pas testés.

Légende exécution locale : **Oui** = tourne sur cette machine sans compte/clé/GPU ;
**Partiellement** = le cœur local marche, une partie exige compte, clé API, service
payant, GPU ou logiciel propriétaire absent ; **Non** = dépendance bloquante
(compte/payant/GPU/logiciel propriétaire).

## Tableau par catégorie

| Catégorie (n) | Outils locaux (existants + en cours) | Local ? | Exemples de skills | Blocages typiques |
|---|---|---|---|---|
| Vidéo et cinéma (1004) | ffmpeg/ffprobe 8.1.2, PIL 10.2, numpy, moviepy+pydub (en cours), yt-dlp (en cours), faster-whisper (en cours), opencv (en cours), Node 24 (Remotion/HyperFrames en théorie) | Partiellement | audio-video, captions-subtitles, auto-editor, beat-sync-montage, claude-shorts, 3d-engineering-video | Génération IA vidéo (Veo/Kling/Runway/Seedance : compte+crédits), avatars/lip-sync GPU, Premiere/DaVinci/CapCut propriétaires absents, Blender différé (voir § Blender) |
| Motion design et animation (512) | ffmpeg, PIL/numpy/matplotlib, Node 24, opencv (en cours) | Partiellement | 2d-generalist, 2d-character-rig-animation, 60fps-animation, accessible-animation | After Effects propriétaire, rendu 3D lourd (Blender différé, Cycles CPU lent sur 4 cœurs partagés), modèles vidéo IA payants |
| Musique et audio (305) | ffmpeg (filtrage/mixage/loudness), pydub (en cours), faster-whisper (en cours), scipy 1.11 | Partiellement | ai-audio-sound-design, afrobeats-genre (écriture) | Suno/ElevenLabs/ACE-Step hébergés : compte+crédits ; Ableton Live payant absent ; génération musicale locale = GPU/modèles lourds |
| Design et image (752) | PIL 10.2, numpy, opencv+rembg+onnxruntime (en cours), LibreOffice 24.2 (exports), matplotlib | Partiellement | 2d-character-sketch, accessibility-review, asset resize (50-asset-resize-global) | Midjourney/FLUX hébergé/Canva/Figma : compte (connecteurs Muse existants pour Canva/Figma, mais pas « local ») ; diffusion locale CPU trop lente/RAM ; Photoshop absent |
| Réseaux sociaux (374) | Python requests, Node, yt-dlp (en cours, lecture publique), ffmpeg/PIL pour les visuels | Partiellement | ab-social-post-tester, ads-linkedin (analyse), caption-writer | Publication/analytics = comptes des plateformes (connecteurs Instagram/Facebook/TikTok/Threads de Muse, hors local) ; APIs ads = compte+clé, souvent payant |
| Marketing et vente (897) | Python (pandas/scipy), sqlite3, duckdb (en cours), LibreOffice Calc | Partiellement | seo-* (~99 skills seo dans les noms), ads-* (~106), pricing, positioning | Données SEO/ads réelles = APIs payantes (Ahrefs, Meta/Google Ads) + comptes ; la partie rédaction/stratégie/calcul est 100 % locale |
| IA et agents (806) | Python 3.12, Node 24, requests, onnxruntime (en cours, petits modèles CPU) | Partiellement | a-evolve, accelerate (config), skills MCP/agents | LLM local différé (Ollama, voir § Ollama) ; la plupart exigent une clé API (OpenAI/Claude/Gemini) ou un GPU (entraînement, diffusion, ComfyUI) ; connecteurs Muse = hors local |
| Développement logiciel (2684) | Python 3.12.3, Node v24.22.1 + npm 10.9.4, git 2.43, gh 2.102, jq 1.7, rg 14.1, sqlite3 3.45 | Partiellement (le plus local des 14) | check, cypress-flake-fixer (analyse), skills web/API/CLI | Absents : docker, java, go, rustc/cargo, php, ruby (skills de ces stacks non exécutables tels quels) ; cloud/déploiement = comptes ; Playwright navigateur non vérifié dans ce groupe |
| Business et productivité (1047) | LibreOffice 24.2.7.2 (Writer/Calc/Impress), python-docx 1.1, openpyxl 3.1, pandas 2.1, pandoc (en cours), sqlite3/duckdb (en cours) | Oui pour documents/calculs, Partiellement dès qu'un SaaS est visé | accounting, abc-xyz-segmentation, academic-cv-builder, access-review | Notion/Slack/Stripe/Shopify/CRM : comptes+clés (connecteurs Muse pour certains) ; pptx absent du système (LibreOffice couvre l'export) |
| Recherche et écriture (664) | Python requests/lxml, pandoc (en cours), LibreOffice, tesseract (en cours, OCR) | Partiellement | academic-paper, abstract-and-title, 0-autoresearch-skill | Bases académiques/APIs parfois clé ou paywall ; rédaction elle-même = modèle de langage (Muse, hors local) ; vérification web = réseau |
| Données et analyse (225) | pandas 2.1.4, numpy 1.26.4, scipy 1.11.4, matplotlib 3.6.3, sqlite3, duckdb (en cours), openpyxl | Oui (cœur), Partiellement pour sources externes | ab-test-analysis, ab-testing, algo-forecast-arima | scikit-learn absent du système (à confirmer dans venv-docs) ; entrepôts cloud/BigQuery = compte+clé ; gros volumes limités par 7,8 Gio RAM |
| Éducation et formation (77) | LibreOffice, pandoc (en cours), PIL/matplotlib (schémas), ffmpeg | Oui pour production de supports, Partiellement pour tutorat IA | biology-tutor, baking-instructor (contenu) | Tutorat conversationnel = LLM (Muse ou Ollama différé) ; LMS = compte |
| Science et santé (71) | numpy/scipy/pandas/matplotlib, sqlite3 | Partiellement | analytical-method-validation, 13c-metabolic-flux (calcul) | Données cliniques/capteurs = comptes/appareils ; certains modèles spécialisés = GPU ou API ; jamais de diagnostic local autonome |
| Divers (86) | Outils système (git, rg, jq, sqlite3), Python | Partiellement | backup-and-restore, accessibility-audit (partie code) | Hétérogène : dépend de la skill (matériel, compte, OS autre que Linux) |

## Comptages indicatifs par nom de skill (index, 9518 lignes listées)

ffmpeg 26, remotion 31, blender 17, whisper 6, comfyui 3, elevenlabs 11, suno 4,
kling 6, runway 4, veo 4, capcut 3, premiere 3, figma 28, canva 24, notion 7,
slack 10, stripe 18, shopify 12, docker 18, kubernetes 10, playwright 16,
sql 38, pdf 24, ocr 7, pytorch 7, huggingface 10, openai 9, claude 52,
gemini 11, youtube 49, tiktok 47, instagram 18, linkedin 25, seo 99, ads 106,
ollama 1. Ces comptes mesurent des noms, pas une exécutabilité.

## Blender — différé (chiffré)

- Archive officielle Linux x64 : 4.5 LTS ≈ 359–360 Mio, 4.2 LTS ≈ 334 Mio
  (listings mirror.blender.org) → sous le seuil de ~1 Go, le disque n'est pas le blocage.
- Blocage réel : téléchargement officiel impossible depuis cette machine le 12 déc. 2026 :
  `download.blender.org`, `mirror.blender.org` et `www.blender.org/download/...`
  répondent tous **403 Forbidden** (Cloudflare, « Your request was blocked » /
  Cf-Mitigated: challenge), y compris avec un User-Agent navigateur et en HTTP.
  Règle du groupe : source officielle blender.org uniquement → aucun miroir tiers,
  aucun contournement. Donc non installé, non testable.
- Utilité CPU si débloqué : modélisation/scripting Python headless et Cycles CPU sur
  petites scènes = faisables mais lents (4 cœurs partagés, RAM disponible 1,5–2,9 Gio) ;
  Eevee headless exige en pratique un contexte GPU/OpenGL, absent ici. Concerne
  ~17 skills « blender » + 3d-engineering-video, 3d-video-studio, 3d-generalist.
- Reprise : retenter le téléchargement officiel plus tard (le 403 peut être temporaire),
  installer dans `~/workspace/tools/blender/`, tester `--version` +
  `--background --python-expr`, puis un rendu Cycles minuscule chronométré.

## Ollama — différé (chiffré)

- Archive officielle actuelle `ollama-linux-amd64.tar.zst` : **1 681 162 041 octets
  (1,57 Gio)** mesurés par en-tête HTTP (ollama.com → release GitHub). L'ancien
  `ollama-linux-amd64.tgz` répond 404. Aucun compte requis pour le local, mais :
- Budget disque du groupe ≤ 2 Go : archive 1,68 Go + plus petit modèle utile
  qwen2.5:1.5b 986 Mo (ou llama3.2:1b 1,3 Go) = **≥ 2,67 Go**, hors budget,
  avant même Blender.
- RAM : disponible observée 1,5 Gio au pire, 2,9 Gio au mieux pendant les
  installations parallèles ; swap déjà ~400 Mio utilisés ; un autre chat fait
  tourner Wav2Lip+torch. Un modèle 1,5B Q4 (~1 Go de poids) + contexte + runtime
  dépasserait le disponible au pire moment → risque d'OOM/swap, inférence CPU lente.
  Un 3B (1,9–2,0 Go) est exclu dans ces conditions.
- Recommandation future (quand RAM libre stable ≥ 4 Gio et budget disque relevé) :
  `qwen2.5:1.5b` (986 Mo, multilingue, bon en français relatif) ou `llama3.2:1b`
  (1,3 Go) ; `qwen2.5:0.5b` (398 Mo) seulement comme jouet de test. Qualité très
  inférieure à Muse : utile hors-ligne/classification, pas pour les skills d'écriture.

## Inventaire système vérifié (12 déc. 2026, which + --version)

Présents : python3 3.12.3 (/usr/bin), node v24.22.1, npm 10.9.4, ffmpeg/ffprobe 8.1.2,
libreoffice 24.2.7.2, git 2.43.0, gh 2.102.0, jq 1.7, rg (ripgrep) 14.1.0,
sqlite3 3.45.1. Absents : convert/magick (ImageMagick), pandoc, tesseract, exiftool,
sox, mediainfo, blender, ollama, docker, java, go, rustc, cargo, php, ruby
(pandoc/tesseract/exiftool en cours d'installation par le groupe docs).
Modules Python système : PIL 10.2.0, numpy 1.26.4, scipy 1.11.4, pandas 2.1.4,
requests 2.31.0, matplotlib 3.6.3, lxml 5.2.1, openpyxl 3.1.2, python-docx 1.1.0,
PyYAML 6.0.1, sqlite3 (stdlib). Absents du système : cv2, torch, sklearn, bs4,
pptx, fitz/PyMuPDF, moviepy, pydub, onnxruntime, duckdb, transformers, diffusers,
rembg, faster_whisper, yt_dlp, librosa, soundfile, aiohttp, httpx, flask, fastapi,
playwright, selenium, reportlab, markdown, jinja2, click, tqdm, cryptography
(plusieurs en cours dans les venv des groupes 1–3).

Espace consommé par ce groupe : ce seul fichier (quelques Ko) ; Blender et Ollama
non installés, aucun téléchargement conservé.
