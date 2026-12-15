# OpenMontage — Un studio de production complet, du script jusqu'au rendu

Source : OpenMontage (github.com/OpenMontageInc/OpenMontage), 81 627 étoiles (nov. 2026), licence **AGPL 3.0**. Le README (776 lignes) et le guide agent (734 lignes) sont copiés dans `references/`.

OpenMontage fait de l'agent un studio de production complet : recherche, script, images, voix, montage et rendu avec Remotion ou HyperFrames. On ouvre son dossier dans Claude Code, qui suit le mode d'emploi du dépôt.

## Workflow

1. Recherche du sujet.
2. Écriture du script.
3. Génération des images et de la voix.
4. Montage.
5. Rendu avec Remotion ou HyperFrames.
6. Export MP4.

Lis `references/README.md` puis `references/AGENT_GUIDE.md` avant de lancer une production.

## Premier essai (sans aucune clé)

```
Fais une vidéo explicative animée de 45 secondes sur la raison pour laquelle le ciel est bleu.
```

## Limites — à connaître

- Il marche sans clé, mais les meilleurs rendus passent par des services payants, avec un plafond de 10 $ par défaut.
- Licence AGPL 3.0 : elle oblige à publier ton code si tu le modifies et le proposes en service en ligne.
- Prérequis : Python 3.10 ou plus, FFmpeg et Node.js 22 ou plus. Rien n'est installé ici.
- Le dépôt contient 141 sous-skills spécialisées (voix, avatars, musique, 3D…) : elles ne sont pas copiées ici. Si une production en a besoin, aller la chercher nommément dans le dépôt upstream.
