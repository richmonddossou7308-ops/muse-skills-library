# MuseTalk temps réel (mode realtime, avatar en cache)

## Use when / Not for
- **Use when** : même présentatrice/visage, plusieurs phrases à générer successivement (assistant, série de clips courts, prototype interactif), GPU suffisant.
- **Not for** : un seul doublage unique (mode normal suffit), petit GPU en espérant du direct, CPU.

## Principe vérifié
- Script dédié scripts/realtime_inference.py et config configs/inference/realtime.yaml, distincts du mode normal (inference.sh v1.5 realtime selon la doc du dépôt).
- **Préparation** une fois : coordonnées visage, latents, masques, images complètes mis en cache sous le dossier résultats de l'avatar (ex. results/v15/avatars/<avatar_id>/ avec coords.pkl, latents.pt, mask/, full_imgs/ selon la documentation du dépôt — vérifier les noms exacts dans la version épinglée).
- Chaque nouvel audio ne refait que : traits Whisper, UNet, décodage VAE, fusion. Le cache rend l'enchaînement rapide.
- Batch temps réel par défaut plus grand qu'en normal (20 contre 8 dans les configs documentées) : VRAM monte avec le batch.

## Réalité des performances
- Temps réel 30 fps+ = **Tesla V100** au README. Sur RTX 3050 Ti 4 Go fp16, le mode normal prend ~5 min pour 8 s : le cache aide, il ne transforme pas un petit GPU en V100.
- Mesurer localement : latence première frame, fps soutenu sur 30 s, VRAM pic, avant de promettre de l'interactif.
- Clips courts hors ligne : mode normal v1.5 plus simple et prévisible.

## Procédure (guide)
1. Vidéo de référence propre, 25 fps, visage stable ; la préparation fige ce cadrage.
2. Préparation une fois (option preparation dans la config realtime), vérifier cache et premier rendu test.
3. Désactiver la préparation pour les audios suivants ; même avatar_id.
4. Audios courts et propres ; contrôler première et dernière phrase de chaque lot (dérive, couture).
5. Visage/cadrage change : nouvelle préparation, jamais réutiliser un cache d'un autre cadrage.

## Pièges
- Cache périmé après changement de source : masque faux, résultats décalés.
- Batch trop grand sur petit GPU : OOM ; réduire le batch d'abord.
- Audio bruité : bouche réagit aux bruits ; nettoyer en amont sans découper la voix mot à mot.
- Confondre fps de génération et fluidité perçue : vérifier la stabilité de la mâchoire.

## Critères mesurables
- fps soutenu au moins égal au fps de sortie visé (25) sur le GPU réel, latence notée, VRAM pic avec marge.
- Aucune couture ni dérive après 5 audios enchaînés sur le même cache.

## Fiche de rendu à remplir avant tout lancement
- Projet / client / usage commercial ou non, tranché par écrit.
- Personne animée : consentement confirmé, source du visage et de la voix.
- Modèle et version exacte, dépôt officiel, date de lecture du README et de la licence.
- GPU réel disponible : modèle, VRAM, CUDA ; jamais le GPU d'un article.
- Extrait test : durée, contenu (silence, bilabiales, voyelles), cadrage 720p.
- Paramètres de départ : uniquement ceux documentés par les auteurs.
- Budget temps : rendu de l'extrait chronométré, extrapolation au clip complet.
- Critère d'arrêt : défaut qui fera changer de réglage, de cadrage ou de modèle.

## Sources à relire le jour de l'usage
- README officiel du dépôt du modèle et son fichier LICENSE.
- Carte des poids (Hugging Face ou ModelScope) : licence parfois différente du code.
- Licences des dépendances : modèle de base, détecteur de visage, encodeur audio.
- Notes de version : une nouvelle version peut changer VRAM, paramètres et licence.

## Erreurs à ne pas commettre
- Citer un score LSE-C/LSE-D hors de son dataset et de son protocole.
- Promettre un temps de rendu lu sur un autre GPU que celui disponible.
- Présenter un outil hébergé avec filigrane comme une solution gratuite.
- Découper la voix mot à mot pour forcer une synchro qui résiste.
- Livrer sans test du silence ni contrôle des fermetures bilabiales.
- Confondre licence du code, licence des poids et licence des dépendances.


## Règles utilisateur non négociables
- Sortie par défaut **720p maximum** (720x1280 vertical ou 1280x720 paysage), jamais HD/1080p sauf demande explicite contraire.
- **Aucun filigrane** : un outil gratuit avec filigrane n'est jamais présenté comme solution gratuite valable.
- **Voix originale entière, jamais découpée mot à mot** pour forcer la synchro : on synchronise l'image sur la voix, pas l'inverse ; découper fait bégayer.
- Consentement : n'animer le visage/la voix d'une personne réelle qu'avec son accord explicite ; refuser les usages trompeurs, diffamatoires ou impersonnels sans consentement. Signaler le contenu synthétique quand le contexte l'exige.
- Ne jamais inventer un chiffre : si le README officiel ne donne pas de VRAM/vitesse/score, écrire « non publié par les auteurs ».
- Aucune installation, aucun compte, aucun paiement, aucune clé API sans accord explicite nommant l'outil et le coût ; cette skill est un guide, pas une autorisation d'exécuter.
