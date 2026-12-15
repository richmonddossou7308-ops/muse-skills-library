# Choisir son modèle image local
## Partir de la machine, pas du modèle rêvé
- Noter RAM totale, GPU et VRAM, système, espace disque libre.
- Mémoire utile = poids + encodeur + VAE + tampon de calcul + système.
- Un fichier de 2,5 Go peut exiger bien plus une fois chargé, cas Z-Image documenté.
- Mac mémoire unifiée : le modèle partage avec le système, marge obligatoire.
- Sans GPU puissant, la lenteur est normale ; choisir léger plutôt qu'attendre des heures.
## Échelle du guide FLAMME
- Dreamshaper 8 SD 1.5 : 2,1 Go, 20 steps, plus léger testé, petites machines.
- Z-Image Turbo : 2,5 Go + 2,7 Go auxiliaires, 8 steps, 16 Go RAM recommandés.
- SDXL Base 1.0 du tableau officiel : 6,9 Go, 30 steps, haute résolution, plus lourd.
- Realistic Vision et Anything v5 : SD 1.5, 2,1 Go, styles spécialisés.
- Ces chiffres sont ceux du README Open Generative AI lu le 2026-12-12, à revérifier.
## Quantification GGUF
- GGUF quantifié réduit taille et mémoire contre une perte qualité à mesurer.
- Niveaux bas type Q3 : mémoire serrée ; niveaux hauts type Q8 : plus fidèle, plus lourd.
- Comparer à prompt et seed égaux, zoom sur visages, mains, texte.
- Encodeur texte quantifié compte aussi dans le budget total.
- Ne pas annoncer un gain de vitesse sans mesure sur la machine cible.
## Steps et résolution
- Steps selon la famille : turbo peu de steps, SD 1.5 autour de ses valeurs documentées, base davantage.
- Résolution native d'abord, upscaling local ensuite plutôt que natif énorme lent.
- Cible vidéo 720p maximum : générer l'image à la taille utile au plan.
- Batch de 1 pour les tests mémoire ; augmenter seulement après mesure.
- Temps par step mesuré = meilleur indicateur, mieux qu'une promesse marketing.
## Décision en 4 questions
- RAM 8 Go ou CPU seul : SD 1.5 léger, point.
- RAM 16 Go ou GPU correct : Z-Image Turbo devient raisonnable.
- Besoin haute résolution native et machine forte : SDXL à tester.
- Échec mémoire ou gel : redescendre d'une classe, ne pas forcer.
- Toujours annoncer coût local 0 €, taille téléchargée et licence du modèle.
## Sources
- README Open Generative AI, tableau sd.cpp et Hardware Notes, lu 2026-12-12.
- Guide FLAMME : modèles image 2 à 7 Go, Z-Image Turbo rapide, Dreamshaper 8 léger.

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
