# PC GPU minimal pour vidéo IA locale : paliers et recommandation

## Principe
- La VRAM décide du modèle accessible ; la RAM système décide de l'offload possible ;
  le disque décide du nombre de modèles gardés (packs de 3 à 45 Go pièce).
- Acheter pour Mochi/SVD spécifiquement est un mauvais calcul en 2026 : modèles figés
  (480p preview, 14–25 frames) dépassés par Wan/LTX/HunyuanVideo-1.5 à VRAM égale.
- Aucun prix n'est affirmé ici : vérifier les prix réels et la disponibilité au Bénin
  (import, garantie, alimentation électrique) avant tout engagement.

## Paliers VRAM sourcés (docs officielles et registre local §9)
| VRAM | Ce qui tourne | Remarques |
|---|---|---|
| 8 Go | CogVideoX-2B dès ~4 Go, FramePack ≥6 Go, SVD offload <8 Go, Wan2.1 1.3B officiel 8,19 Go (limite) | Entrée de gamme vidéo locale, 480p |
| 12 Go | Wan 5B quantifié, LTX FP8, Mochi GGUF Q4 selon rapports communautaires | Mochi borderline : offload lourd, clips courts |
| 16 Go | Mochi Q8/offload plus confortable, HunyuanVideo-1.5 offload ~14 Go, LTX FP8 | Palier équilibré recommandé |
| 24 Go | Mochi FP8 <20 Go confortable, Wan2.2 TI2V-5B officiel 720p, diffusers Mochi bf16 ~22 Go | Palier production locale sérieuse |
| 60–80 Go | Mochi référence Genmo ~60 Go, SVD A100, HunyuanVideo 45–60 Go | Datacenter, hors budget personnel |

## RAM système et disque à prévoir
- 32 Go RAM minimum dès l'offload (encodeurs T5/UMT5 chargés en RAM système) ;
  64 Go confortable pour Mochi et les gros packs quantifiés.
- Disque NVMe : ≥50 Go libres pour un modèle + encodeur + VAE ; 200 Go si plusieurs
  modèles (Wan + LTX + Mochi) et historique de clips.
- CPU : 8 cœurs réels suffisent en appoint GPU ; le GPU fait le travail de diffusion.
- Alimentation et refroidissement dimensionnés pour la carte : génération = charge
  GPU soutenue de minutes à heures, pas un pic de jeu vidéo.

## Recommandation pour cet utilisateur
1. Cible raisonnable : GPU 16 Go VRAM + 32 Go RAM + NVMe 1 To — Wan/LTX/Hunyuan 480–720p,
   SVD facile, Mochi possible en quantifié sans en faire le critère d'achat.
2. Si budget serré : 12 Go VRAM + 32 Go RAM, en acceptant quantification et patience.
3. Éviter 8 Go si l'objectif est Mochi ou du 720p natif : déception prévisible.
4. En attendant : VM actuelle pour motion design/montage + génération hébergée gratuite
   sans filigrane, enchaînée selon la règle des outils ; aucun achat sans accord explicite.
5. Avant achat : lister 3 clips types visés (durée, résolution, image-to-video ou texte)
   et vérifier qu'un modèle du palier les produit, licence commerciale comprise.

## Pièges
- Cartes « 16 Go » à bus mémoire lent : la bande passante compte autant que la capacité.
- RAM système 16 Go avec gros encodeurs : l'offload devient le goulot, voire OOM.
- Promesses de tutoriels sans palier VRAM ni temps : exiger frames, résolution, steps, temps.
- Oublier le coût électrique et la chaleur d'une génération locale intensive au quotidien.

## Sources (lues le 12 déc. 2026)
- Mochi officiel (~60 Go, H100) : https://huggingface.co/genmo/mochi-1-preview
- Registre local §9, paliers vérifiés : ~/workspace/tools/REGISTRE-OUTILS.md
- Packs Mochi GGUF/FP8 mesurés : https://modelfit.io/video/mochi-1/
- Wan GGUF benchmarks : https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF/blob/main/BENCHMARKS.md

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM (~0,8–2 Go libres), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » sans le temps de calcul : le coût CPU est le vrai prix.
