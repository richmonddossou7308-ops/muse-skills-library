# Hallo4 — DPO haute fidélité sur Wan2.1-1.3B

## Quand l'utiliser
Use when evaluating Hallo4 preference-optimized dynamic portrait animation on a Wan2.1-1.3B backbone for consented photo plus audio. Not for assuming released weights, VRAM or licence terms that the official README has not confirmed in the copy you actually read.

Personnes réelles : consentement documenté uniquement. Refuser célébrité,
collègue, client ou voix sans autorisation écrite vérifiable. Signaler le
caractère synthétique quand le contexte peut tromper le public.

## Source officielle
- Dépôt / référence : fudan-generative-vision/hallo4 (papier SIGGRAPH Asia 2025, dépôt cité par le papier)
- Lire README et LICENSE actuels avant installation ou promesse client.
- Aucune installation, aucun téléchargement de poids, aucun compte et
  aucun paiement sans accord explicite de l'utilisateur.
- Ne jamais inventer paramètre, VRAM, licence ou résolution absents de
  la documentation officielle effectivement lue.

## Licence exacte et restrictions
- Non vérifiée dans un README officiel lu ici : vérifier LICENSE du dépôt et licence Wan2.1 avant tout usage commercial. Ne pas affirmer MIT/Apache sans lecture.
- Distinguer licence du code, des poids, du modèle de base et des
  composants tiers ; la plus restrictive gouverne la livraison.
- Usage commercial : seulement si chaque couche l'autorise par écrit.

## Matériel
- GPU / VRAM : GPU/VRAM : non indiqués dans la doc officielle lue ici. Backbone annoncé Wan2.1-1.3B dans la littérature secondaire, à confirmer au dépôt.
- CPU : CPU seul non documenté, non réaliste pour DiT vidéo.
- Prévoir disque pour poids et caches, Linux/CUDA selon README officiel.
- Tester un clip de 5 secondes avant tout long montage.

## Entrées requises
- Portrait + audio, mouvement squelettique selon papier ; formats exacts à lire dans le dépôt officiel avant production.
- Photo nette, visage dégagé, lumière régulière, pas de main sur la bouche.
- Audio propre, voix seule de préférence, niveau constant, langue testée.
- Règles utilisateur : image-to-video, clips courts pour longs montages,
  sortie 720p par défaut, aucun filigrane.

## Étapes
1. Ouvrir le dépôt officiel et lire README + LICENSE en entier avant installation.
2. Vérifier présence réelle code/poids et commandes d'inférence ; si absent, ne rien promettre.
3. Tester 5 s sur portrait consentant, comparer Hallo3/EchoMimicV3 à audio égal.
4. Exporter 720p sans filigrane seulement après validation visuelle.

## Paramètres documentés
- DPO = alignement préférence humaine (papier)
- Temporal motion modulation (papier)
- Paramètres numériques : non indiqués ici, lire config officielle

## Supériorité concrète vs Wav2Lip
- Vs Wav2Lip : corps/expressions/mouvement squelettique générés, fidélité préférence optimisée selon papier.
- Potentiellement plus léger que Hallo3 CogVideoX-5B si backbone 1.3B confirmé.
- Wav2Lip reste référence doublage rapide et fidèle au cadre.
- Aucun modèle n'est « parfait » ni « 1000x meilleur » en tout : mesurer
  sync, identité, netteté, mains, fond et temps sur le même extrait.
- Wav2Lip garde l'avantage doublage d'une vraie vidéo, coût et fidélité
  du cadre ; ces modèles gagnent quand il faut créer tête, expressions,
  torse ou fond depuis une photo.

## Pièges réels
- Risque principal : disponibilité/licence/VRAM non confirmées dans lecture officielle ici.
- Ne jamais vendre un rendu Hallo4 avant test réel.
- Français : plusieurs modèles entraînés EN/ZH ; valider sync française
  sur plosives et voyelles avant annonce.
- Dents, yeux, cheveux, lunettes, bijoux et mains sont les zones à zoomer.
- Garder audio original intact ; ne pas découper la voix mot à mot.

## Critères qualité avant livraison
- Preuve dépôt+poids+licence archivée
- Test 5 s identité/sync
- Comparaison A/B même audio
- Comparer première et dernière frame à la photo source.
- Lire en muet puis avec son, à taille téléphone.
- Vérifier durée, résolution 720p, absence de filigrane et fichier lisible.

## Limites honnêtes
- Skill d'évaluation prudente, pas promesse production.
- EMO2/Hallo4 : vérifier sortie réelle avant annonce.
- Résultat dépendant photo/audio/GPU ; aucun rendu garanti sans test.
- Si licence, VRAM ou accès ne sont pas confirmés, le dire avant travail.
