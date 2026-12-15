# LatentSync ou MuseTalk pour doubler une vidéo : test A/B

## Use when / Not for
- **Use when** : une vidéo existante précise doit être redoublée et les deux candidats sont envisageables avec le GPU disponible.
- **Not for** : décider sur brochure, animer une photo, générer le corps.

## Différences qui comptent vraiment
| Critère | MuseTalk 1.5 | LatentSync 1.5 | LatentSync 1.6 |
|---|---|---|---|
| Zone bouche | 256x256 | 256 | **512x512** |
| VRAM publiée | 4 Go fp16 testé (lent) | 8 Go min | 18 Go min |
| Vitesse | un pas, 30 fps+ sur V100 | diffusion 20-50 steps, lent | diffusion, plus lent |
| Licence | MIT, commercial clair | Apache-2.0 code | Apache-2.0 code, OpenRAIL++ poids HF |
| Force | itération, petit GPU, couture réglable | précision labiale (SyncNet) | netteté dents/lèvres |
| Faiblesse | articulation parfois molle, 256 px | flou dents | VRAM, jitter si guidance haute |

## Protocole A/B
1. Même extrait test 5-8 s (silence, bilabiales, /a/, /u/, sourire, légère rotation), même voix entière, même cadrage 720p.
2. MuseTalk v1.5 défauts (extra_margin 10, parsing jaw) ; LatentSync exemple officiel (steps 20, guidance 1.5).
3. Noter avec la grille qualité (silence éliminatoire, dents, couture, identité, stabilité).
4. Noter temps de rendu/seconde et VRAM pic réels.
5. Égalité qualité : MuseTalk pour vitesse/licence ; LatentSync 1.6 seulement si gros plan l'exige et GPU 18 Go+.
6. MuseTalk bouche molle et LatentSync jitter : un réglage de chaque (marge/masque ; guidance), re-noter, une seule itération.

## Cas tranchés d'avance
- GPU 8 Go ou moins, ou beaucoup de clips : MuseTalk 1.5.
- Très gros plan présentatrice, GPU 24 Go, clip héros : LatentSync 1.6 après lecture OpenRAIL++.
- Commercial sans ambiguïté licence : MuseTalk.
- Tête doit bouger autrement que dans la source : ni l'un ni l'autre, modèle photo/corps (InfiniteTalk, EchoMimicV3).

## Livraison
- Durée complète par segments vérifiés, remux voix originale entière, export 720p sans filigrane, contrôle début/milieu/fin et silence.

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
