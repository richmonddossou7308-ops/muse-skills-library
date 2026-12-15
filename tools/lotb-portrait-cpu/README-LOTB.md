# Lot B — vidéo+audio synchronisés et animation portrait sur CPU (13 déc. 2026)

Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU. Budget lot ≤ 4 Go, consommé 76 Mo.

## Testé réellement ici
- Warping TPS classique maison (NumPy + OpenCV déjà installé, aucun téléchargement) :
  portrait synthétique dessiné en code (aucune personne réelle), 512×512, 50 frames,
  25 fps, 2 s, 583 ms/frame sous charge parallèle, RSS max 265 Mo, sortie H.264+AAC
  50 Ko. Preuve : `proof-tps-opencv-512.mp4`, frame `proof-frame-25.png`,
  script `test_tps_opencv.py`. Cartoon seulement, pas photoréaliste, pas un avatar.
  Note : OpenCV 5 a retiré `createThinPlateSplineShapeTransformer`, d'où l'implémentation NumPy.
  Le ton audio muxé suit l'ouverture de bouche (démo de synchro, pas de la parole).

## Bloqué — LivePortrait
Clone officiel KlingAIResearch/LivePortrait présent dans `LivePortrait/` (commit
9b294b3, 2026-06-02) mais **non exécuté** : le contenu a échoué un contrôle de
risque d'exécution ; ne pas lancer son code, ne pas copier ses fichiers, sans
accord explicite de l'utilisateur. Lecture texte seulement : code MIT, modèles
InsightFace non commerciaux, `flag_force_cpu` officiel dans la config, entrée
256×256, ~130M paramètres, poids humains ~522 Mo, 14,77 ms/frame RTX 4090,
aucun chiffre CPU officiel. Poids non téléchargés, aucun venv créé.

## Écartés (preuves officielles)
- FOMM : MIT, 256×256, checkpoint vox ~729 Mo via Drive/Yandex, qualité 2019.
- TPSMM : MIT, 256×256, vox ~351 Mo, meilleur en grande pose, CPU non chiffré.
- EDTalk-A : audio direct 256, pack HF ~1,98 Go, Python 3.8, entraîné 2×3090,
  CPU non documenté ; seul candidat audio léger à tester si exécution autorisée.
- AniPortrait : diffusion SD1.5 512, ~10,3 Go de poids + base, OOM 10 Go VRAM
  documenté, 16-24 Go pratique. Non.
- DreamTalk : checkpoints retirés du public, demande e-mail académique,
  recherche/non commercial malgré MIT code. Non.
- SadTalker : déjà prouvé ici 1 h 24 / 11 s. Écarté production.
- Audio natif ouvert le plus léger : Kandinsky 6.0 Video Lite 3B, MIT,
  44 kHz lip-sync 5 s, mais 16 Go VRAM officiel + pack ~27,8 Go
  (encodeur Qwen2.5-VL 16,6 Go inclus). LTX-2.5 ~66 GiB, MiniMax H3 ~42,5 Go
  quantifié : tous GPU, aucun CPU.

## Verdict honnête
Aucune équivalence audio natif sur ce CPU. Réel ici : hébergé gratuit sans
filigrane pour l'audio natif (Flow, LoreMotion, §14) ; local = génération
muette/motion design + voix entière + animation portrait par conduite
(LivePortrait si exécution autorisée) ou TPS classique cartoon, synchro
segment assumée, jamais présentée comme lip-sync phonème.

## Skills (porte admit-skill.py, dédup contre lots parallèles)
Installées ADMISES AVEC RÉSERVE : `kandinsky6-lite-audio-video`,
`liveportrait-cpu-force-cpu`. Écartées pour doublon avec un lot parallèle :
choix portrait CPU et pipeline audio-sync (déjà couvertes). Bibliothèque :
10101 dossiers au contrôle. Consentement documenté écrit exigé partout
pour visage/conduite/voix de personnes réelles.
