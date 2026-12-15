# Claude Code Video Toolkit — Un atelier vidéo complet dans Claude Code

Source : Digital Samba (github.com/digitalsamba/claude-code-video-toolkit), licence MIT, 2 657 étoiles (nov. 2026). Un atelier vidéo complet à ouvrir dans Claude Code : il écrit le script, fait la voix off et la musique, et rend le film avec Remotion. Modèles de démo produit, de notes de version et de Shorts explicatifs.

## Les 16 sous-skills (dossier `skills/`)

- **remotion** et **remotion-official** — rendu Remotion.
- **ffmpeg** — assemblage et encodage.
- **moviepy** — montage Python.
- **elevenlabs** — voix off ElevenLabs.
- **acestep** — musique.
- **blender** — scènes 3D Blender.
- **ideogram4** — images.
- **ltx2** — vidéo.
- **qwen-edit** — retouche d'images.
- **playwright-recording** — enregistrement navigateur.
- **parody-short** — Shorts parodiques.
- **synthetic-ui-demo** — démos d'interface synthétiques.
- **video-design** — direction vidéo.
- **runpod** — calcul cloud RunPod.
- **youtube-stats** — statistiques YouTube.

Lis la sous-skill qui correspond à la tâche avant d'agir.

## Utilisation

```
git clone https://github.com/digitalsamba/claude-code-video-toolkit.git
cd claude-code-video-toolkit
claude
```

Puis dans Claude Code : `/setup` puis `/video`.

## Limites

- Prérequis : Node.js 22 ou plus, uv conseillé. Rien n'est installé ici.
- Les voix et les plans générés par IA tournent sur le propre compte de calcul en ligne de l'utilisateur (Modal ou RunPod). Comme il utilise Remotion, sa licence s'applique (gratuite jusqu'à 3 salariés).
