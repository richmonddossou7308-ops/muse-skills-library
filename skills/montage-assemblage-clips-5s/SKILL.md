---
name: montage-assemblage-clips-5s
description: Pipeline complet d'assemblage d'un épisode ou d'une pub verticale 720×1280 depuis des clips de 5 s : journal de montage, ordre, voix entière synchronisée, sous-titres, son, QA et livraison mesurée. Activer pour produire une partie d'épisode ou une pub de bout en bout. Ne pas activer pour une seule étape isolée (utiliser la skill de l'étape) ni pour générer les clips sources.
---

# Assemblage complet : clips de 5 s → épisode livrable

## Quand activer / ne pas activer
- Activer : production complète d'une partie d'épisode, d'une pub verticale ou d'un clip TikTok depuis des clips courts et une voix.
- Ne pas activer : une étape seule (sous-titres, son, QA ont leurs skills) ; génération des clips sources.

## Pipeline en 8 étapes
1. Cadrage : format choisi (`realisatrice-monteuse-sept-formats`), durée cible, identité visuelle figée en jetons.
2. Voix d'abord : meilleure prise retenue (`montage-silences-faux-departs-meilleure-prise`), texte exact validé, durée mesurée — elle fixe la durée des plans.
3. Tri des clips A/B/C et continuité (`montage-continuite-raccords-clips-ia`) ; liste des plans manquants avant tout assemblage.
4. Journal de montage : tableau plan par plan (n°, source, début/fin source, durée, réplique ou action, technique de raccord, effet sonore). C'est la source de vérité reproductible.
5. Assemblage image : taille de chaque plan à l'action/réplique, coupes franches, cartons de transition pour tout saut de lieu/temps.
6. Sous-titres mot à mot ou répliques clés (`clip-vertical-sous-titres-mot-a-mot`), synchronisés sur la voix entière.
7. Son : musique duckée, un effet discret par action, normalisation -14 LUFS (`montage-son-actions-sfx-discrets`).
8. QA frames + mesures (`montage-qa-frames-controle-final`), 3 accroches montées si le clip doit tester son ouverture (`trois-accroches-par-clip`), livraison avec chiffres et lien direct.

## Journal de montage (format minimal)
```markdown
| Plan | Source | Source début–fin | Durée | Réplique/action | Raccord | Son |
|---|---|---|---|---|---|---|
| 01 | clip-01.mp4 | 0.6–4.4 | 3.8 | Accroche question | coupe franche | pop carton |
```

## Règles de production
- 720×1280, H.264, yuv420p, AAC ; jamais de HD par défaut, jamais de filigrane laissé.
- Ré-encoder le moins possible : tailler et concaténer en copie quand les codecs sont homogènes, un seul encodage final sinon.
- Cadence soutenable : 2 épisodes/jour = environ 12 clips/jour à générer ; si les quotas gratuits ne suivent pas, le dire et publier moins plutôt que publier non vérifié.
- Rien n'est publié sans la QA ; pour TikTok @[compte], la première vidéo exige en plus le feu vert explicite de l'utilisateur avec légende et réglages présentés.

## Livraison type
Fichier final + cover + légende structurée + mesures (durée, résolution, taille, LUFS) + réserves honnêtes (plan en Ken Burns, étoile d'outil recadrée, synchro au segment) + lien direct téléchargeable.

## Application [chaîne] / TikTok
- C'est le pipeline par défaut de chaque partie des [chaîne] (IG/FB, créneaux 9–11 h et 15–17 h observés plus forts) et de la première vidéo TikTok du 15 déc. après feu vert.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple de planning d'une partie d'épisode
- Jour J matin : voix validée et meilleure prise retenue (30 min), tri des clips A/B/C (20 min), journal de montage (15 min).
- Assemblage image et cartons : 45–90 min selon le nombre de plans et les reprises de continuité.
- Sous-titres, son, normalisation : 30 min. QA frames et corrections : 30 min. Cover, légende, 3 accroches : 20 min.
- Total réaliste : 3–4 h de travail machine + relectures pour une partie propre ; annoncer ce délai plutôt que promettre l'instantané.
## Quand un plan manque en cours d'assemblage
- D'abord chercher dans les clips écartés : un plan B raccourci ou un insert suffit souvent.
- Sinon générer un seul clip ciblé dans la chaîne d'outils gratuits, ou assumer un carton de transition.
- Jamais boucher un trou avec un plan d'un autre lieu sans carton : le saut inexpliqué casse la scène.
- Noter le plan manquant et la parade choisie dans le journal, pour ne pas refaire le diagnostic à la reprise suivante.

## Dossier de production type
- `01-voix/` prises et voix retenue ; `02-clips/` sources triées A/B/C ; `03-plans/` plans taillés.
- `04-journal/` journal de montage et registre de continuité ; `05-livraison/` final, cover, légende, rapport QA.
- Noms de fichiers datés et versionnés : `episode03-partie2-v1.mp4`, jamais « final-final ».
- Une reprise repart du journal et des plans taillés, pas d'un réassemblage complet.
## Critères d'arrêt avant publication
- QA frames au vert, mesures écrites, accroche choisie, légende relue, créneau de publication décidé.
- Si un critère manque et que le créneau passe : publier au créneau suivant plutôt que publier non vérifié.
