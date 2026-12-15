# Z-Image Turbo local
## Faits vérifiés
- Diffusion Transformer, 8 steps turbo selon le README officiel Open Generative AI.
- Taille annoncée là : 2,5 Go + 2,7 Go de fichiers auxiliaires partagés.
- Auxiliaires : encodeur texte Qwen3-4B (2,4 Go) et VAE FLUX (335 Mo), téléchargés une fois.
- Recommandation README : 16 Go de RAM (7,4 Go de poids + 2,4 Go de tampon de calcul).
- Mac M-series 8 Go : blocage système connu, rester sur SD 1.5.
- Licence des poids GGUF leejet/Z-Image-Turbo-GGUF : Apache-2.0, suivant le modèle d'origine Tongyi-MAI.
## Quand le choisir
- Machine récente avec RAM confortable et envie d'un modèle moderne rapide en steps.
- Prompts en langage naturel détaillé plutôt que listes de tags SD 1.5.
- Texte dans l'image et composition soignée à tester, sans garantir le résultat.
- Pas le choix « léger » : Dreamshaper 8 reste l'option petite machine.
- Pas pour une machine 8 Go partagée avec le système et le navigateur.
## Mise en route locale
- Open Generative AI desktop : Settings → Local Models, installer sd.cpp, télécharger Z-Image Turbo et ses auxiliaires.
- Image Studio : activer le bascule Local à côté du sélecteur de modèle, aucune clé API.
- Première génération : prompt simple, résolution modérée, mesurer temps et mémoire.
- Garder les auxiliaires : ils sont partagés avec Z-Image Base, ne pas les retélécharger.
- Espace disque à prévoir avant téléchargement, connexion stable pour plusieurs Go.
## Réglages prudents
- Respecter l'esprit turbo : peu de steps, ne pas copier 30-50 steps d'un modèle base.
- CFG bas documenté dans l'exemple GGUF officiel (1.0) ; vérifier selon l'interface utilisée.
- Quantification GGUF plus basse si VRAM serrée, comparer à seed égale.
- Résolution finale adaptée à 720p vidéo ou à l'affiche, upscaling local ensuite si besoin.
- Negative prompt : ne pas supposer le même poids qu'en SD 1.5, tester avec et sans.
## Limites honnêtes
- Rapide en steps ne veut pas dire léger en mémoire.
- Qualité réelle dépend de la quantification et du prompt ; montrer un test avant une série.
- Aucun filigrane local, gratuit sans compte, mais électricité et temps machine restent à l'utilisateur.
- Paramètre non documenté pour la version installée : s'abstenir plutôt qu'inventer.
## Sources
- README officiel Open Generative AI, tableau sd.cpp et Hardware Notes, lu 2026-12-12.
- Carte leejet/Z-Image-Turbo-GGUF (Apache-2.0, composants), lue via recherche 2026-12-12.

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
