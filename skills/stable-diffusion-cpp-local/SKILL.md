# stable-diffusion.cpp local
## Principe
- Moteur C/C++ léger basé sur ggml, esprit llama.cpp pour la diffusion, sans pile Python/PyTorch.
- Formats de poids documentés : safetensors, ckpt/pth, GGUF quantifié selon le modèle.
- Backends : CPU toutes plateformes, Metal Apple Silicon, CUDA/Vulkan/ROCm Linux/Windows selon le build.
- Dans Open Generative AI, sd.cpp s'installe en un clic via Settings → Local Models, rien en système.
- Projet en développement actif : options CLI susceptibles de changer, relire l'aide après mise à jour.
## Avant de lancer
- Identifier le modèle exact et ses fichiers auxiliaires éventuels (encodeur texte, VAE) dans la doc du modèle.
- Vérifier licence du modèle séparément de celle du moteur ; un moteur libre ne libère pas les poids.
- Estimer RAM/VRAM : poids + tampon de calcul, pas seulement la taille du fichier.
- Prévoir l'espace disque : modèles image du guide entre environ 2 et 7 Go.
- Aucun compte ni clé pour le local ; si une clé est demandée, c'est la voie cloud, pas sd.cpp.
## Réglages de départ sûrs
- Commencer petit : résolution native du modèle, steps documentés, une image test.
- SD 1.5 : le README Open Generative AI teste 512x512, 12 steps, cfg 7.5, euler_a comme sanity test.
- Z-Image Turbo : 8 steps turbo documentés ; ne pas appliquer les steps SD 1.5.
- Seed fixe pour comparer un seul changement à la fois.
- Monter résolution/steps seulement après un premier succès mesuré en temps.
## Mémoire et lenteur
- CPU seul : fonctionner mais lent ; annoncer le temps sans promettre de chiffre non mesuré.
- Quantification GGUF plus basse : fichier et mémoire réduits, qualité à vérifier visuellement.
- Offload CPU et tuilage VAE existent dans l'écosystème sd.cpp selon build/modèle : vérifier les flags du binaire.
- Si le système se fige, modèle trop gros pour la RAM : redescendre de classe, ne pas insister.
- Fermer les grosses applications avant un modèle proche de la limite RAM.
## Qualité et règles
- Sortie finale 720p maximum pour la vidéo ; image dimensionnée au besoin réel, pas de surenchère.
- Aucun filigrane ajouté par le moteur local ; vérifier quand même le fichier livré.
- Garder prompt, seed, modèle, steps dans une note pour reproduire.
- Ne pas inventer un paramètre : flag absent de l'aide du binaire = ne pas l'utiliser.
## Sources
- README officiel Open Generative AI, Engine 1 sd.cpp et Hardware Notes, lu 2026-12-12.
- Documentation stable-diffusion.cpp (leejet) via résultats officiels, formats et backends.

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
