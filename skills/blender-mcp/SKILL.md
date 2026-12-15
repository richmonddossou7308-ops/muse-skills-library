# Blender MCP — Des vidéos en 3D, sans connaître Blender

Source : Blender MCP (MCP for Blender), de Siddharth Ahuja (github.com/ahujasid/mcp-for-blender), licence MIT, 34 982 étoiles (nov. 2026). Blender est le logiciel de 3D libre et gratuit. Ce repo ne contient AUCUN SKILL.md : cette skill est un guide écrit à partir de son README (copié dans `references/README.md`).

Blender MCP laisse Claude piloter Blender : il crée les objets, pose les matières, règle la lumière et la caméra, puis regarde le rendu pour vérifier son travail. Ce n'est pas un outil officiel de la Blender Foundation.

## Brancher Blender à Claude Code

Prérequis : Blender 3.0 ou plus, Python 3.10 ou plus, et uv (installé avec son installateur officiel, pas avec pip).

```
claude mcp add blender uvx mcp-for-blender
uvx mcp-for-blender install-addon
```

Dans Blender : Edit → Preferences → Add-ons → activer « Interface: MCP for Blender ». L'extension démarre quand Blender s'ouvre. Vérifier avec la touche N (vue 3D) → onglet MCP for Blender → Start MCP Server si besoin.

Installateur tout-en-un (README) : `curl -LsSf https://www.mcp-for-blender.com/install.sh | sh` — NE PAS le lancer sans l'accord explicite de l'utilisateur : il installe uv si besoin et branche les apps compatibles.

## Règles de sécurité — à respecter

- Enregistre le fichier Blender AVANT de demander quoi que ce soit : par défaut, Claude peut lancer n'importe quel code Python dans Blender. Le mode sûr, avec `BLENDER_MCP_SAFE_MODE=1`, vérifie chaque script avant de le lancer.
- Construire la scène avec Claude ne coûte rien ; les modèles gratuits de Poly Haven se passent de clé. Les modèles 3D générés par IA (Meshy, Tripo, Hyper3D…) passent par l'offre Premium ou par les propres clés payantes de l'utilisateur.
- Un relevé anonyme d'usage est actif par défaut ; `DISABLE_TELEMETRY=true` le coupe.
- Ne lance qu'un seul serveur à la fois (pas Claude Code et Cursor en même temps).

## Premier essai

Ouvre Blender, puis demande : « Crée une scène low poly dans un donjon, avec un dragon qui garde un pot d'or. Ensuite, règle la lumière comme dans un studio et pointe la caméra vers la scène. »

## Limites

Rien n'est installé ici : ni Blender, ni uv, ni l'add-on. Cette skill est un guide ; l'installation se fait sur l'ordinateur de l'utilisateur, avec son accord.
