# DICE-Talk — émotions désentrelacées

## Quand l'utiliser
Use when a consented portrait must show controlled vivid emotions such as happy, angry or surprised while speaking, using DICE-Talk identity-emotion disentanglement for non-commercial evaluation. Not for commercial delivery under CC BY-NC-SA, neutral presenter work where EchoMimicV3 suffices, or CPU runs.

Personnes réelles : consentement documenté uniquement. Refuser célébrité,
collègue, client ou voix sans autorisation écrite vérifiable. Signaler le
caractère synthétique quand le contexte peut tromper le public.

## Source officielle
- Dépôt / référence : toto222/DICE-Talk (README via sources, ACM MM 2025)
- Lire README et LICENSE actuels avant installation ou promesse client.
- Aucune installation, aucun téléchargement de poids, aucun compte et
  aucun paiement sans accord explicite de l'utilisateur.
- Ne jamais inventer paramètre, VRAM, licence ou résolution absents de
  la documentation officielle effectivement lue.

## Licence exacte et restrictions
- CC BY-NC-SA 4.0 selon badge/LICENSE cités : non-commercial, partage à l'identique. Vérifier LICENSE dépôt avant usage.
- Distinguer licence du code, des poids, du modèle de base et des
  composants tiers ; la plus restrictive gouverne la livraison.
- Usage commercial : seulement si chaque couche l'autorise par écrit.

## Matériel
- GPU / VRAM : README cité : GPU 20GB+ VRAM recommandé, Python 3.10, Linux.
- CPU : CPU seul non documenté/non réaliste.
- Prévoir disque pour poids et caches, Linux/CUDA selon README officiel.
- Tester un clip de 5 secondes avant tout long montage.

## Entrées requises
- Portrait + audio + émotion cible ; SVD img2vid-xt + whisper + pose_guider checkpoints.
- Photo nette, visage dégagé, lumière régulière, pas de main sur la bouche.
- Audio propre, voix seule de préférence, niveau constant, langue testée.
- Règles utilisateur : image-to-video, clips courts pour longs montages,
  sortie 720p par défaut, aucun filigrane.

## Étapes
1. Installer PyTorch CUDA adapté + ffmpeg + requirements selon README officiel.
2. Télécharger checkpoints DICE-Talk/SVD/whisper-tiny.
3. Tester même audio en neutral/happy/angry/surprised pour isoler émotion vs identité.
4. Usage non-commercial tracé, 720p sans filigrane.

## Paramètres documentés
- Émotions démo neutral/happy/angry/surprised
- Paramètres numériques : lire config officielle, non inventés

## Supériorité concrète vs Wav2Lip
- Vs Wav2Lip : émotions faciales générées et contrôlées, tête/expressions, identité séparée de l'émotion selon papier.
- Wav2Lip ne crée aucune émotion si source neutre.
- Wav2Lip fidélité fond/vitesse supérieures.
- Aucun modèle n'est « parfait » ni « 1000x meilleur » en tout : mesurer
  sync, identité, netteté, mains, fond et temps sur le même extrait.
- Wav2Lip garde l'avantage doublage d'une vraie vidéo, coût et fidélité
  du cadre ; ces modèles gagnent quand il faut créer tête, expressions,
  torse ou fond depuis une photo.

## Pièges réels
- Émotion exagérée = caricature/identité perdue.
- Licence NC-SA bloque client payant.
- 20GB+ recommandé.
- Français : plusieurs modèles entraînés EN/ZH ; valider sync française
  sur plosives et voyelles avant annonce.
- Dents, yeux, cheveux, lunettes, bijoux et mains sont les zones à zoomer.
- Garder audio original intact ; ne pas découper la voix mot à mot.

## Critères qualité avant livraison
- Émotion lisible sans changer personne
- Sync maintenue sous émotion forte
- Pas de grimace figée
- Comparer première et dernière frame à la photo source.
- Lire en muet puis avec son, à taille téléphone.
- Vérifier durée, résolution 720p, absence de filigrane et fichier lisible.

## Limites honnêtes
- Spécialiste émotion, pas présentateur commercial par défaut.
- Résultat dépendant photo/audio/GPU ; aucun rendu garanti sans test.
- Si licence, VRAM ou accès ne sont pas confirmés, le dire avant travail.
