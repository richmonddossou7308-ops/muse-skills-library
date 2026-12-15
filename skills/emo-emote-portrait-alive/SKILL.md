# EMO / EMO2 — référence fermée, pas de poids ouverts vérifiés

## Quand l'utiliser
Use when assessing Alibaba EMO expressive talking or singing portrait claims, checking whether EMO2 weights exist, or routing to a hosted emo-v1 API versus open alternatives. Not for promising local EMO/EMO2 generation, downloading unofficial weights, or commercial use without current Alibaba terms and documented consent.

Personnes réelles : consentement documenté uniquement. Refuser célébrité,
collègue, client ou voix sans autorisation écrite vérifiable. Signaler le
caractère synthétique quand le contexte peut tromper le public.

## Source officielle
- Dépôt / référence : HumanAIGC/EMO page projet/papier ; aucune sortie code/poids ouverts vérifiée dans les sources lues
- Lire README et LICENSE actuels avant installation ou promesse client.
- Aucune installation, aucun téléchargement de poids, aucun compte et
  aucun paiement sans accord explicite de l'utilisateur.
- Ne jamais inventer paramètre, VRAM, licence ou résolution absents de
  la documentation officielle effectivement lue.

## Licence exacte et restrictions
- Pas de licence open-source vérifiée pour poids EMO ; API hébergée emo-v1 selon conditions Alibaba Cloud actuelles à lire. EMO2 : aucune release officielle vérifiée ici.
- Distinguer licence du code, des poids, du modèle de base et des
  composants tiers ; la plus restrictive gouverne la livraison.
- Usage commercial : seulement si chaque couche l'autorise par écrit.

## Matériel
- GPU / VRAM : GPU/VRAM local : non applicable/non indiqué, pas de poids ouverts vérifiés. API citée secondairement 512x512 ou 512x704 15fps audio <=60s : revérifier doc Alibaba avant usage.
- CPU : CPU local non applicable sans modèle.
- Prévoir disque pour poids et caches, Linux/CUDA selon README officiel.
- Tester un clip de 5 secondes avant tout long montage.

## Entrées requises
- Recherche : image portrait + audio parole/chant. API : selon doc officielle du moment.
- Photo nette, visage dégagé, lumière régulière, pas de main sur la bouche.
- Audio propre, voix seule de préférence, niveau constant, langue testée.
- Règles utilisateur : image-to-video, clips courts pour longs montages,
  sortie 720p par défaut, aucun filigrane.

## Étapes
1. Vérifier page projet officielle et dépôt : code/poids réellement présents ou seulement papier/démos.
2. Si API : lire région, prix, limites, licence outputs, consentement, filigrane avant compte/paiement.
3. Comparer à EchoMimicV3/InfiniteTalk ouverts sur même audio consentant.
4. Ne jamais installer poids tiers se réclamant EMO sans provenance/licence.
5. Livrer seulement via route vérifiée, 720p sans filigrane si API le permet.

## Paramètres documentés
- Aucun paramètre local officiel à documenter sans release
- API paramètres : doc Alibaba actuelle uniquement

## Supériorité concrète vs Wav2Lip
- Vs Wav2Lip papier : expressions/micro-expressions/tête/chant générés, très supérieur en expressivité démontrée.
- Mais indisponible localement vérifié : supériorité non exploitable sans API.
- Wav2Lip disponible, fidèle, léger malgré bouche floue.
- Aucun modèle n'est « parfait » ni « 1000x meilleur » en tout : mesurer
  sync, identité, netteté, mains, fond et temps sur le même extrait.
- Wav2Lip garde l'avantage doublage d'une vraie vidéo, coût et fidélité
  du cadre ; ces modèles gagnent quand il faut créer tête, expressions,
  torse ou fond depuis une photo.

## Pièges réels
- Vidéos virales EMO ne prouvent pas accès public.
- EMO2 annonces secondaires non vérifiées.
- API régionale/prix/limites changeantes.
- Français : plusieurs modèles entraînés EN/ZH ; valider sync française
  sur plosives et voyelles avant annonce.
- Dents, yeux, cheveux, lunettes, bijoux et mains sont les zones à zoomer.
- Garder audio original intact ; ne pas découper la voix mot à mot.

## Critères qualité avant livraison
- Preuve accès officiel datée
- Conditions commerciales écrites
- Test consentant avant promesse
- Comparer première et dernière frame à la photo source.
- Lire en muet puis avec son, à taille téléphone.
- Vérifier durée, résolution 720p, absence de filigrane et fichier lisible.

## Limites honnêtes
- Skill de tri honnête : EMO est référence qualité, pas outil local gratuit vérifié.
- Résultat dépendant photo/audio/GPU ; aucun rendu garanti sans test.
- Si licence, VRAM ou accès ne sont pas confirmés, le dire avant travail.
