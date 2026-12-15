# Budget GPU vidéo locale
## La VRAM décide d'abord
- Vidéo locale du guide : carte NVIDIA ou AMD requise via Wan2GP.
- Wan 2.1 1.3B : environ 8 Go VRAM, 480p, entrée de gamme documentée.
- Modèles 14B : autre classe, lents sur GPU grand public selon le README officiel.
- LTX-2 Distilled du tableau : 720p, 8 steps, exigences à lire dans sa doc.
- VRAM annoncée n'inclut pas toujours pics, cache et autres applications.
## Classes de décision
- Pas de GPU dédié ou Mac seul : pas de vidéo locale Wan2GP, déporter ou rester image.
- Environ 8 Go VRAM : Wan 2.1 1.3B 480p, clips 5 s, patience.
- Plus de VRAM : tester modèles supérieurs un par un, mesurer avant série.
- RAM système faible : l'offload peut échouer même si la VRAM semble suffire.
- Disque : poids vidéo volumineux, prévoir marge avant téléchargement.
## Stratégie qualité 720p
- Générer au natif stable du modèle, souvent 480p sur petit GPU.
- Upscaler localement vers 720p, annoncer la méthode honnêtement.
- Plans de 5 s, image de départ soignée quand I2V est documenté.
- Éviter mouvements complexes qui exigent plus de frames et de mémoire.
- Un clip test chronométré vaut mieux qu'une estimation inventée.
## Coûts réels
- Logiciel et modèle local : 0 €, aucun compte, aucun filigrane.
- Électricité, usure, temps d'attente : réels mais non chiffrés sans mesure.
- GPU loué, Colab payant, API cloud : payants, jamais présentés gratuits.
- Achat de carte : prix du moment à vérifier, ne pas citer de mémoire.
- Comparer coût par clip seulement avec temps mesuré sur la machine.
## Signaux d'arrêt
- OOM répété au natif du plus petit modèle : machine inadaptée, ne pas insister.
- Gel système : fermer, redescendre de modèle/résolution.
- Temps par clip incompatible avec le délai : changer de voie et le dire.
- Chaleur/bruit laptop : sessions courtes, ventilation, pas de rendu nuit non surveillé.
- Paramètre mémoire non documenté : vérifier dans l'outil installé avant usage.
## Sources
- README Open Generative AI, Wan2GP et Hardware Notes, lu 2026-12-12.
- Carte Wan-AI Wan2.1-T2V-1.3B : 8,19 Go VRAM, 480p.

## Checklist avant de conclure
- Machine cible nommée : système, RAM, GPU et VRAM si pertinent.
- Modèle exact et version ou fichier identifiés, pas seulement la famille.
- Licence du modèle vérifiée séparément de celle de l'outil.
- Taille de téléchargement et espace disque annoncés avant lancement.
- Coût écrit noir sur blanc : 0 € local, ou payant nommé avec accord.
- Aucune clé, aucun compte demandé pour la voie locale gratuite.
- Premier test petit et chronométré avant toute série.
- Seed, prompt et réglages notés pour reproduire le résultat.
- Fichier produit inspecté : dimensions, durée si vidéo, filigrane absent.
- Résolution finale conforme à la cible 720p maximum côté vidéo.
- Défauts visuels cherchés : mains, visages, texte, cohérence temporelle.
- Limites dites honnêtement : natif ou upscalé, mesuré ou estimé.
- Source officielle relue si une étape diffère de cette skill.
- Aucun paramètre inventé : absent de la doc installée, absent du plan.
- Plan B nommé si la machine ne tient pas le modèle choisi.
- Validation utilisateur demandée avant publication ou dépense.
- Téléchargements tiers évités : dépôt officiel ou carte modèle officielle.
- Conclusion limitée à ce qui a été réellement vérifié.
