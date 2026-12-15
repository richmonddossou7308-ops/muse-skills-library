# Budget temps et RAM d'un modèle vidéo local : méthode de calcul

## Formule RAM (à appliquer avant tout téléchargement)
RAM requise ≈ poids diffusion + encodeur texte + VAE + activations + runtime.
- Poids : paramètres × octets/paramètre (fp32 4, bf16/fp16 2, FP8 1, Q8 ~1, Q4 ~0,5).
- Encodeur texte souvent oublié : UMT5-XXL/T5-XXL = 2,9–3,7 Go même quantifié Q4,
  11,4 Go en bf16 officiel Wan ; il peut dépasser le modèle vidéo lui-même (Wan 1.3B).
- Activations : croissent avec frames × résolution × canaux latents ; le décodage VAE
  de 163 frames Mochi en pleine précision est documenté à ~70 Go sans tuilage.
- Marge de sécurité : viser RAM libre mesurée ≥ 1,5× le pack de poids, sinon swap/OOM.
- Sur la VM de référence (7,8 Go total, ~0,8–2 Go libres), tout pack >2 Go est exclu
  en pratique tant que d'autres travaux tournent.

## Formule temps (ordre de grandeur, puis mesure)
Temps ≈ frames × steps × coût d'un passage du réseau à la résolution visée.
- Doubler les steps double le temps (mesuré sur SVD GPU : 20→40 steps ≈ ×2).
- CFG > 1 double les passages (conditionnel + inconditionnel) sauf distillation CFG=1.
- Distillation (Lightning/LCM/Turbo) divise les steps : AnimateDiff 25→4 steps fait
  passer le CPU de ~2 min/frame à ~20 s/frame selon la doc Tenstorrent.
- Résolution : passer de 416×240 à 832×480 multiplie les pixels par 4, le temps suit.
- Toujours convertir en minutes par seconde de vidéo livrée, fps de sortie inclus,
  plus interpolation/upscale éventuels vers 720×1280.

## Exemples chiffrés sourcés (12 déc. 2026)
| Cas | Calcul | Résultat |
|---|---|---|
| AnimateDiff CPU standard | 16 f. × 2 min, 2 s à 8 fps | ~32 min/clip, ~16 min/s de vidéo |
| AnimateDiff-Lightning CPU | 16 f. × 20 s, 2 s à 8 fps | ~5 min 20/clip, ~2 min 40/s |
| SVD-XT A100 80 Go | 25 f., réglages par défaut officiels | ~180 s/clip (GPU datacenter) |
| Wan2.1 1.3B RTX 4090 officiel | 5 s 480p sans quantification | ~4 min/clip |
| Wan1.3B GGUF Q4 RTX PRO 6000 | 65 f. 832×480, 20 steps | ~104 s/clip, un run publié |
| Mochi référence Genmo | 163 f. 480p, ~60 Go VRAM | temps non publié, H100 recommandé |
| Image locale DreamShaper LCM | 512×512, 6 steps, sous charge | 495 s, RSS 1,64 Go (ancre CPU locale) |

## Seuils de décision
- <2 Go RAM libre : aucun modèle vidéo de diffusion ; motion design/interpolation seulement.
- Pack complet ≤2 Go et steps ≤4 : expérimentation CPU envisageable, clip ≤2 s, basse résolution.
- GPU 8 Go VRAM : Wan1.3B/CogVideoX-2B/FramePack/SVD offload ; 12–16 Go : Mochi GGUF
  borderline à confortable selon quantification ; 24 Go : Mochi FP8, Wan 5B 720p officiel.
- Si le temps estimé dépasse le délai client, basculer en hébergé gratuit sans filigrane
  plutôt que de lancer un calcul qui saturera la machine partagée.

## Discipline de mesure
1. Mesurer RAM libre et charge avant (free -h), pas les valeurs théoriques.
2. Tester au plus petit format (frames, résolution, steps) et extrapoler linéairement.
3. Noter seed, steps, CFG, résolution, frames, temps mur, pic RSS, dans le journal.
4. Étiqueter chaque chiffre : mesuré ici / publié par la source / estimation extrapolée.
5. Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.

## Sources (lues le 12 déc. 2026)
- Tenstorrent AnimateDiff CPU : https://docs.tenstorrent.com/tt-vscode-toolkit/lessons/animatediff-video-generation/
- SVD-XT officiel : https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt
- Mochi officiel : https://huggingface.co/genmo/mochi-1-preview
- Registre local §8–§9 : ~/workspace/tools/REGISTRE-OUTILS.md

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
