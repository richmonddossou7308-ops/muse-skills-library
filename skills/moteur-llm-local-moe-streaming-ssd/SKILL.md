# Moteur LLM local MoE avec streaming d'experts depuis le SSD

## Quand activer
Évaluer ou choisir un moteur d'inférence locale qui fait tourner un modèle
MoE (mixture of experts) plus gros que la RAM/VRAM en répartissant les poids
entre GPU, RAM et SSD, avec préchargement des experts actifs (type Magnitude,
llama.cpp avec offload d'experts, AirLLM). Utile quand on promet « un gros
modèle sur un ordinateur normal, gratuitement et en privé ».

## Quand ne pas activer
- Modèle dense qui tient entièrement en RAM/VRAM : un moteur classique
  (Ollama, llama.cpp, LM Studio) suffit, voir les skills LLM local génériques.
- Besoin d'un agent de code rapide au quotidien : vérifier d'abord les
  routes gratuites officielles hébergées, souvent plus rapides et plus fortes.
- Machine sans GPU et RAM totale inférieure au minimum annoncé par l'éditeur :
  conclure infaisable pour les gros modèles, ne pas installer pour « essayer ».

## Principe à expliquer honnêtement
Un MoE sparse n'active qu'une fraction de ses paramètres par token
(ex. 35B totaux, 3B actifs). Le moteur garde couches partagées et experts
fréquents en VRAM/RAM et streame le reste depuis le SSD NVMe en lecture
seule, avec prédiction/préchargement. Cela rend le modèle *chargeable*,
pas automatiquement *rapide* : la vitesse dépend du cache d'experts,
de la bande passante SSD/RAM, du CPU/GPU et du contexte KV.

## Porte de faisabilité (mesurer, ne pas croire la page)
1. RAM totale et disponible réelle (`free -h`), cœurs, GPU/VRAM, type de SSD,
   espace libre. Comparer au minimum officiel du modèle visé, pas au slogan.
2. Lire les benchmarks officiels : quelles machines exactement ? Si tous les
   chiffres viennent de GPU dédiés ou de 32-128 Go de mémoire unifiée,
   aucun chiffre ne vaut pour un CPU seul avec 8 Go.
3. Taille du modèle quantifié sur disque, paramètres actifs, contexte annoncé,
   mémoire KV à contexte réaliste d'agent (outils, fichiers), pas seulement
   les poids.
4. Vitesse utile pour un agent : préremplissage (prefill) d'un long contexte
   et décodage en tokens/s. Quelques tokens/s = inutilisable en agent de code,
   même si « ça tourne ».
5. Qualité réelle du modèle local face aux modèles hébergés gratuits
   disponibles : un 4B local ne remplace pas un modèle frontier gratuit.

## Sécurité et licences
- Ne jamais lancer un script d'installation distant en une ligne sans le lire,
  vérifier la source officielle et préférer un paquet signé ou une release
  avec somme de contrôle.
- Licence du moteur ≠ licence des poids : vérifier chaque modèle et chaque
  quant communautaire (droits commerciaux, usage, redistribution).
- « Rien ne sort de la machine » n'est vrai qu'après téléchargement et si
  l'application n'a ni télémétrie ni compte : vérifier, ne pas relayer.
- Streaming SSD en lecture seule : pas d'usure flash significative, mais
  lectures intensives = chaleur, bruit, contention avec le reste du système.

## Décision type
- Machine ≥ minimum officiel + GPU ou mémoire unifiée confortable :
  essai encadré sur un modèle, mesure tokens/s et qualité sur tâches réelles.
- Machine sous le minimum, CPU seul, RAM partagée avec d'autres travaux :
  ne pas installer le gros modèle ; au mieux un petit modèle dense local
  pour hors-ligne/privé, en sachant sa faiblesse, et garder les routes
  hébergées gratuites comme moteur principal.
- Toujours rapporter : chiffres officiels et leurs machines, mesures locales,
  écart entre promesse et faisabilité, aucun téléchargement sans accord.
