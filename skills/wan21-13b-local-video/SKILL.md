# Wan 2.1 1.3B local
## Faits vérifiés
- Modèle texte-vers-vidéo Wan 2.1 1.3B, licence Apache-2.0 sur la carte officielle Wan-AI.
- Carte officielle : environ 8,19 Go de VRAM, compatible presque tous les GPU grand public.
- Résolution soutenue 480p ; 720p possible selon la carte mais moins stable.
- Exemple officiel : 832x480, tâche t2v-1.3B ; clip 5 s 480p en environ 4 min sur RTX 4090 sans optimisation.
- Dans Open Generative AI via Wan2GP : plus léger, 480p, environ 8 Go VRAM.
## Stratégie 720p honnête
- Générer en 480p natif, propre et stable, plutôt que forcer un 720p instable.
- Upscaler localement ensuite vers 720x1280 ou 1280x720 selon orientation.
- Dire clairement « généré 480p, upscalé 720p », jamais « natif 720p ».
- Clips de 5 s assemblés pour les formats longs, conformément à la règle utilisateur.
- Image-to-video seulement si la variante installée le documente ; ce 1.3B-ci est T2V.
## Prompt vidéo
- Une action principale, un mouvement caméra, une lumière, une durée mentale de 5 s.
- Décrire début et fin de l'action pour éviter les métamorphoses.
- Personnages : traits stables répétés, pas de foule complexe sur petit modèle.
- Texte à l'écran : éviter de le demander au modèle, l'ajouter au montage.
- Seed et prompt notés pour refaire un plan raté sans tout régénérer.
## Mémoire et vitesse
- 8 Go VRAM est un ordre de grandeur documenté, pas une garantie sur toute carte.
- Options officielles en cas d'OOM : offload du modèle et encodeur texte sur CPU selon l'outil.
- Quantification/offload Wan2GP peuvent aider, au prix de la vitesse.
- Mesurer un premier clip court avant de lancer une série.
- RAM système et disque comptent aussi : poids, cache et exports.
## Qualité et règles
- Aucun filigrane local, gratuit sans compte sur GPU personnel.
- Vérifier visages, mains, cohérence temporelle image par image sur les plans sensibles.
- Licence Apache-2.0 du modèle ne dispense pas des droits sur les images d'entrée éventuelles.
- Ne pas inventer fps, durée max ou steps : lire les réglages de la version installée.
## Sources
- Carte Wan-AI/Wan2.1-T2V-1.3B, lue via recherche 2026-12-12.
- README Open Generative AI, tableau Wan2GP, lu 2026-12-12.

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
