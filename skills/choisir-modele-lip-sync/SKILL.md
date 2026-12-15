# Choisir un modèle lip-sync (comparatif vérifié)

## Use when / Not for
- **Use when** : trancher, preuves à l'appui, quel modèle open-source remplace Sync.so/Rask AI ou dépasse Wav2Lip, pour (a) re-synchroniser la bouche d'une vidéo existante, ou (b) faire parler une photo.
- **Not for** : lancer une inférence (skills latentsync-*, musetalk-*), générer une voix, ou promettre « 1000x meilleur » : aucun benchmark public ne soutient un facteur 1000 ; dire l'écart réel (résolution de bouche, licence, mouvements).

## D'abord séparer les deux tâches (erreur n°1)
| Tâche | Entrée | Modèles adaptés | Ce qui bouge |
|---|---|---|---|
| Re-sync / doublage | vidéo existante + nouvel audio | LatentSync, MuseTalk, Wav2Lip, InfiniteTalk (mode vidéo) | bouche seule (Latent/Muse/Wav2Lip) ; tête/corps régénérés (InfiniteTalk) |
| Photo parlante | photo + audio (+ prompt) | Hallo2/3, EchoMimicV2/V3, InfiniteTalk (mode image), MultiTalk, HunyuanVideo-Avatar, Sonic, FantasyTalking, OmniAvatar, Memo | lèvres + tête, parfois buste/corps |

Comparer un modèle « bouche seule » à un modèle « corps entier » sur le seul LSE-C est trompeur : ils ne font pas le même travail.

## Tableau vérifié (README/licences officiels lus déc. 2026 ; « non publié » = absent du README)
| Modèle | Tâche | Zone générée | VRAM inférence publiée | Licence code / poids | Défaut réel principal |
|---|---|---|---|---|---|
| Wav2Lip (2020, référence basse) | vidéo/photo+audio | bouche 96x96 | non publiée (petit GAN) | **non commerciale / recherche** (entraîné LRS2) | bouche floue, dents indistinctes, interdit en commercial |
| MuseTalk 1.5 (Tencent Music Lyra) | vidéo/photo+audio | visage 256x256 | testé 4 Go fp16 (RTX 3050 Ti laptop, ~5 min pour 8 s) ; 30 fps+ sur Tesla V100 | **MIT / commercial autorisé** par les auteurs | 256 px mou en gros plan 720p ; bouche parfois peu articulée |
| LatentSync 1.5 (ByteDance) | vidéo+audio | 256x256 | **8 Go min** | Apache-2.0 / vérifier carte modèle | flou dents/lèvres (corrigé en 1.6) |
| LatentSync 1.6 | vidéo+audio | **512x512** | **18 Go min** | Apache-2.0 code / **OpenRAIL++ carte HF 1.6** | VRAM élevée ; pas temps réel ; pas de release depuis juin 2025 |
| Hallo2 (Fudan) | photo+audio | portrait 512, SR jusqu'à 4K | non publiée ; GPU testé A100 | MIT, mais SR S-Lab 1.0 et InsightFace non commercial | chaîne longue ; licences mixtes |
| Hallo3 (Fudan, CVPR 2025) | photo+audio | portrait, DiT CogVideoX-5B | non publiée au README ; poids très lourds | MIT code, lié licence CogVideoX-5B | très lourd |
| EchoMimicV2 (Ant Group) | photo+audio | semi-corps | GPU testés A100 80G / RTX 4090D 24G / V100 16G | Apache-2.0 code ; README academic research, carte poids sans licence claire | ambiguïté licence poids ; OOM longues vidéos |
| EchoMimicV3/Flash (Ant, AAAI 2026) | photo+audio+prompt | jusqu'à 768x768 (Flash) | **12 Go (Flash, 8 steps)**, 16 Go via ComfyUI | **Apache-2.0 modèles** | récent, écosystème plus mince |
| InfiniteTalk (MeiGen/Meituan) | vidéo ou photo+audio | 480p/720p, tête+corps | non publiée ; low-VRAM + quantification | **Apache-2.0** | base Wan2.1-I2V-14B lourde ; dérive couleur après ~1 min en image-to-video selon README |
| MultiTalk (MeiGen, NeurIPS 2025) | photo+audios multiples | 480p/720p, multi-personnes | low-VRAM 480p sur une RTX 4090 (24 Go) | Apache-2.0 | ~15 s documentées ; multi-flux à préparer |
| HunyuanVideo-Avatar (Tencent) | photo+audio, multi-personnages, émotion | ex. 704x768 | **24 Go min très lent, 96 Go recommandé** ; 10 Go TeaCache | **Tencent Hunyuan Community** : exclut UE/Royaume-Uni/Corée du Sud, >100M MAU licence à demander | licence territoriale ; très lourd |
| Sonic (Tencent, CVPR 2025) | photo+audio | portrait | testé GPU unique 32 Go, Linux, CUDA requis | **non commerciale** ; commercial = API Tencent Cloud payante | interdit en commercial auto-hébergé ; lent |
| FantasyTalking (AMAP/Alibaba) | photo+audio+prompt | 512x512 testé, base Wan2.1-14B-720P | 40 Go sans offload, 20 Go (7B persistants), 5 Go (0 persistant, 42,6 s/it A100, 81 frames) | Apache-2.0 | Sync-C faible (3,75-3,78) malgré belle image |
| OmniAvatar 14B | photo+audio | portrait | 8-36 Go selon offload (16 s/step A800 36 Go ; 22,1 s/step à 8 Go) | Apache-2.0 (vérifier carte) | lent par step ; lourd |
| Memo | photo+audio | portrait expressif | non publiée de façon fiable ici | vérifier repo avant tout usage | ne pas recommander sans lecture licence/doc |

## Benchmarks : lire LSE-C/LSE-D sans se faire piéger
- LSE-C (confiance SyncNet, haut = mieux) et LSE-D (distance, bas = mieux) viennent du papier Wav2Lip. Sensibles au crop/luminosité, **une vidéo réelle peut scorer moins qu'une générée** (HDTF réel Sync-C 8,20 / Sync-D 6,89 dans le papier OmniAvatar ; InfiniteTalk 9,18/6,84 en photo animée) : dépasser le réel prouve surtout qu'on optimise le juge SyncNet.
- Ne comparer qu'à **même dataset, même protocole, même tâche**. Photo animée, papier InfiniteTalk tableau 2 : FantasyTalking Sync-C 3,78, Hallo3 7,20, OmniAvatar 7,06, InfiniteTalk 9,18. Papier OmniAvatar : MultiTalk 7,63, OmniAvatar 7,62, HunyuanVideo-Avatar 7,31, Hallo3 6,89, FantasyTalking 3,75. Ne pas mélanger les deux séries.
- Compléter par : test du silence, gros plan dents, profil 3/4, occlusions (main/micro), identité, clignements, jugement humain en muet puis avec son.

## CPU sans GPU : réponse honnête
- **Aucun modèle de diffusion ci-dessus n'est utilisable en production sur une VM CPU sans GPU** : les README exigent CUDA/NVIDIA ; « low-VRAM » suppose toujours un GPU.
- MuseTalk suppose aussi CUDA ; son argument est la faible VRAM (4 Go fp16 testé), pas le CPU.
- Wav2Lip seul historiquement envisageable sur CPU pour de courts tests, mais lent, 96x96, **non commercial** : pas une voie de production gratuite pour des pubs.
- VM sans GPU : préparer/nettoyer les entrées localement, inférence sur GPU loué/Colab gratuit quand disponible, ou hébergé sans filigrane validé. Ne jamais promettre un rendu local CPU.

## Arbre de décision rapide
1. Vidéo existante, GPU 4-8 Go, commercial : **MuseTalk 1.5**.
2. Vidéo existante, GPU 18 Go+, netteté bouche : **LatentSync 1.6** (vérifier OpenRAIL++).
3. Vidéo existante, GPU 8 Go, qualité > vitesse : **LatentSync 1.5**.
4. Photo vers présentatrice, GPU 12 Go, commercial propre : **EchoMimicV3-Flash**.
5. Longue vidéo, tête/corps suivent, 480/720p : **InfiniteTalk** (streaming, low-VRAM).
6. Plusieurs locuteurs : **MultiTalk** ou HunyuanVideo-Avatar (licence territoriale !).
7. Long portrait depuis photo, GPU type A100 : Hallo2 ; éviter sa SR 4K si S-Lab/InsightFace pose problème.
8. Écarter en commercial auto-hébergé : **Wav2Lip, Sonic** ; lecture licence indispensable : Hunyuan, EchoMimicV2 poids, Hallo SR.

## Critères mesurables avant de recommander
- Noter : VRAM pic réelle, temps de rendu par seconde vidéo, résolution de bouche effective, silence sans mouvement parasite, dents lisibles en pause, dérive d'identité à 10/30/60 s.
- Exiger un test 5-8 s représentatif (même cadrage, même langue — le français n'est pas la langue d'entraînement principale de plusieurs encodeurs audio) avant tout long rendu.
- Vérifier licence code **et** poids **et** dépendances le jour même : elles diffèrent souvent.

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

## CONCLUSION — Meilleur que Wav2Lip sur CE CPU (machine réelle de l'utilisateur)
Machine de référence : **4 cœurs partagés, 7,8 Go RAM totale dont ~2,1 Go disponibles, 124 Go disque, Python 3.12, AUCUN GPU**. Critères : tourne réellement dans ~2 Go RAM, bouche plus nette ou plus juste que Wav2Lip (96x96, non commercial), licence utilisable, installation réaliste en Python 3.12 (ou 3.11 via venv/conda).

### Classement vérifié par les docs
| Rang | Candidat | CPU officiel ? | RAM / poids publiés | Vitesse sourcée | Licence | Verdict sur cette machine |
|---|---|---|---|---|---|---|
| **1** | **DH_live_mini** (kleinlee/DH_live, base DINet_mini) | **Oui** : support CPU ajouté 2025-03-11, inférence web sans GPU temps réel sur mobile | **39 Mflops/frame**, visage **128**, ressources web gzip <2-3 Mo, sans entraînement individuel ; RAM exacte non publiée au README | temps réel mobile annoncé par les auteurs | **MIT** (mais autorisation commerciale web/logo via matesx.com à vérifier avant vente) | **Choix recommandé n°1** : seul candidat à la fois CPU officiel, léger, sans entraînement par personne, visage 128 > 96 de Wav2Lip |
| 2 | Wav2Lip + GFPGAN (restauration) | Wav2Lip CPU possible mais lent ; GFPGAN Apache-2.0 ajoute une passe lourde | poids Wav2Lip petits, GFPGAN plus lourd ; RAM exacte non publiée | aucune vitesse CPU officielle publiée | Wav2Lip **non commercial** ; GFPGAN Apache-2.0 ; CodeFormer S-Lab non commercial | Bouche plus nette visuellement, mais licence Wav2Lip bloque le commercial et la passe restauration sature 2,1 Go RAM : dépannage non commercial seulement |
| 3 | Ultralight Digital Human (anliyuan) | Inférence légère mobile annoncée, mais entraînement par personne sur GPU NVIDIA | 1100 Mflops/frame, visage 160 (tableau DH_live) | temps réel téléphone annoncé par l'auteur | **aucun fichier LICENSE** dans le dépôt (badge Apache sans licence) | Écarté : entraînement GPU par identité + licence absente |
| 4 | DINet (original, NetEase) | Pas de mode CPU officiel documenté ; recherche AAAI 2023 | non publiés simplement | non publiée CPU | vérifier dépôt | Écarté en direct ; sa déclinaison mini vit dans DH_live_mini (rang 1) |
| 5 | VideoReTalking | Non : Python 3.8 + CUDA 11.1, torch 1.9 cu111 au README | checkpoints via Drive, taille non publiée au README | non publiée CPU | Apache-2.0 dépôt mais disclaimer personal/research/non-commercial et dépendances Wav2Lip/GFPGAN/GPEN | Écarté : stack 2021 incompatible Python 3.12, GPU supposé, licence ambiguë |
| 6 | IP-LAP / TalkLip | Non : PyTorch CUDA (TalkLip torch 1.12 cu113, entraînement batch 8 ~24 Go GPU) | checkpoints recherche LRS2 | non publiée CPU | recherche, données LRS2 | Écartés : GPU et données non commerciales |
| 7 | MuseTalk 1.5 | **Non** : aucun mode CPU officiel ; CUDA requis, plancher GPU 4 Go fp16 (~5 min/8 s) | UNet ~3,4 Go, plusieurs Go de modèles au total | 30 fps+ V100 uniquement | MIT | Excellent sur GPU, **impossible ici** : ne pas tenter sur CPU |
| 8 | LatentSync 1.5/1.6 | **Non, GPU-only prouvé par doc** : VRAM min publiée 8 Go (1.5) / 18 Go (1.6), diffusion Stable Diffusion | checkpoints diffusion lourds | non temps réel même sur GPU | Apache-2.0 code / OpenRAIL++ poids 1.6 | **Impossible ici** |
| 9 | Duix.Avatar / duix.ai | Non : NVIDIA RTX 4070 recommandé, 32 Go RAM, ~70 Go de téléchargements, Docker | 32 Go RAM requis | — | licence custom, seuil 100k utilisateurs / 10M USD | Écarté : 15x la RAM disponible |

### Choix recommandé n°1 : DH_live_mini, avec ses limites honnêtes
- Pourquoi meilleur que Wav2Lip ici : visage 128 contre 96, 39 Mflops/frame (28x moins que les 1100 d'Ultralight selon le tableau officiel), aucun entraînement par personne, MIT, support CPU officiel.
- Limite Linux importante du README : sur **Linux/macOS, préparation des données et serveur web oui, synthèse vidéo hors ligne non** (demo_mini.py Windows seulement). Sur cette VM Linux, le chemin est donc : préparer l'avatar, lancer le serveur web, rendre/capturer côté navigateur, puis composer en 720p. Ne pas promettre un export MP4 direct sous Linux.
- Ce n'est pas de la diffusion photoréaliste : bouche 2D légère, adaptée présentatrice/avatar préparé, pas doublage d'une vidéo quelconque.
- Commercial : MIT pour le code, mais le README renvoie à une autorisation matesx.com pour retirer le logo de la partie web — vérifier avant de vendre un rendu avec logo.
- Audio d'entrée documenté : WAV mono 16 kHz. Voix entière, jamais découpée mot à mot.

### Commandes d'installation exactes, prêtes à exécuter (NE PAS exécuter sans accord explicite)
Adaptées du README officiel (Python 3.11 demandé ; la VM est en 3.12, donc environnement dédié 3.11 si conda disponible, sinon venv 3.12 à tester prudemment) :
```bash
git clone https://github.com/kleinlee/DH_live.git
cd DH_live
conda create -n dh_live python=3.11
conda activate dh_live
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
# Télécharger les checkpoints depuis les liens BaiduDrive/GoogleDrive du README officiel
# et les décompresser dans checkpoint/ : DINet_mini/epoch_40_new.pth,
# lstm/lstm_model_epoch_325.pkl, scrfd_2.5g_kps.onnx,
# face_landmarker_256x256.pt, matanyone2.pth
python data_preparation_mini.py video_data/000002/video.mp4 video_data/000002 --matting
python data_preparation_web.py video_data/000002
python web_demo/server.py
# Puis ouvrir http://localhost:8888/static/MiniLive.html
```
Notes d'exécution : limiter les threads (OMP_NUM_THREADS=4) vu les 4 cœurs partagés ; surveiller la RAM (~2,1 Go libres) pendant la préparation ; tester d'abord 5 secondes et mesurer fps/RAM réels avant tout long rendu ; composer la sortie finale en 720p sans filigrane, sous réserve de l'autorisation logo ci-dessus.
