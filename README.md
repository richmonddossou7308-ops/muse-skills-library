# Skills et outils — bibliothèque complète

Export public de **11 203 skills indexées (11 217 dossiers dans `skills/`)** pour agents IA (format `SKILL.md` + `skill.yaml`, avec références et scripts texte/code) et du socle d'outils locaux associés (`tools/`), mis à jour le 23 décembre 2026 (+423 skills depuis le 16 décembre). **Export anonymisé** : nom personnel, pseudos, nom de boutique, numéros de téléphone et e-mails personnels ont été remplacés par des placeholders neutres (`[nom]`, `[boulangerie]`, `[numéro WhatsApp]`, `[email]`).


## Installation rapide

Voir **[INSTALL.md](INSTALL.md)** : téléchargez le ZIP (bouton **Code → Download ZIP**) ou clonez le dépôt, choisissez vos skills dans `SKILLS-INDEX.md`, copiez les dossiers voulus depuis `skills/` vers le dossier skills de votre IA (Muse, Claude Code `~/.claude/skills/`, Codex ou tout agent compatible `SKILL.md`), redémarrez l'agent et testez avec une demande correspondant à la description du skill.

## Contenu

- `skills/` — un dossier par skill : `SKILL.md` (instructions), `skill.yaml` (métadonnées, catégorie), références et scripts associés.
- `tools/` — registre, README, manifests épinglés, wrappers et scripts des outils locaux installés (voir section ci-dessous).
- `SKILLS-INDEX.md` — index classé par catégories (développement logiciel, vidéo et cinéma, business et productivité, marketing et vente, design et image, IA et agents, recherche et écriture, motion design et animation, réseaux sociaux, musique et audio, données et analyse, divers, éducation et formation, science et santé).

## Ce qui n'est pas inclus

Pour garder le dépôt léger et sûr, cet export exclut : les exemples média et binaires lourds (vidéos, GIF, images, audio, polices, modèles), les dépôts `.git` internes, `node_modules`, environnements virtuels, caches, fichiers `.env` et identifiants.

## Avertissements

- **Licences variées** : ces skills proviennent de sources multiples et de créations originales. Chaque skill reste soumise à la licence de sa source d'origine quand elle existe ; aucune licence globale n'est accordée par ce dépôt. Vérifiez la licence avant tout usage commercial.
- **Aucune garantie** : contenu fourni tel quel, sans garantie d'exactitude, de sécurité ou d'adéquation. Relisez et testez avant d'exécuter un script, surtout ceux qui touchent au réseau, aux comptes ou aux paiements.
- Certains skills décrivent des services tiers payants ou nécessitant un compte/clé API ; les mentionner ne les rend ni gratuits ni connectés.
- Les skills de sécurité ne doivent être utilisées que sur vos propres systèmes ou avec une autorisation écrite.

## Outils locaux (`tools/`)

En plus des skills, ce dépôt publie le **socle d'outils locaux** qui permet de
les exécuter sans compte ni paiement quand c'est possible : registre complet
testé sur Ubuntu 24.04 sans GPU ([`tools/REGISTRE-OUTILS.md`](tools/REGISTRE-OUTILS.md)),
README par outil, manifests épinglés (`package.json`/`package-lock.json`,
`requirements.txt` des venv Python), wrappers et scripts maison, et notes de
licences ([`tools/LICENCES.md`](tools/LICENCES.md)).

Couverture : média/vidéo/audio (ffmpeg, yt-dlp, faster-whisper, moviepy),
image CPU (OpenCV, rembg, Real-ESRGAN ONNX), docs/données (pandoc, tesseract,
ExifTool, qpdf, DuckDB), design/motion (Remotion, HyperFrames, GSAP, Manim,
resvg, Inkscape, Blender, Natron, Playwright), image/vidéo IA CPU
(stable-diffusion.cpp + DreamShaper 8 LCM, Wan 2.1 1.3B GGUF, ComfyUI),
interpolation RIFE/OpenCV DIS, portrait CPU, analyse de code locale (Codacy).

**Volontairement non inclus** : binaires, modèles/poids IA, venv,
`node_modules`, caches et médias de preuve (≈ 22 Go en local, quelques
centaines de Ko de texte ici). Chaque README donne la source officielle, la
version épinglée et, quand il existe, le sha256 pour réinstaller à
l'identique. Attention aux licences restrictives signalées dans
`tools/LICENCES.md` (Remotion, context-mode, modèles OpenRAIL/non commerciaux).
