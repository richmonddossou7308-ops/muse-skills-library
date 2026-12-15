# Dreamshaper 8 local
## Faits vérifiés
- Checkpoint SD 1.5 de Lykon, polyvalent photo/illustration selon les cartes du modèle.
- README Open Generative AI : 2,1 Go, 20 steps, option testée la plus légère sur Mac.
- Sanity test documenté : 512x512, 12 steps, cfg 7.5, euler_a, seed fixe.
- Sur M2 avec Metal actif, environ 1-2 s/step annoncés ; environ 10 s/step signale un repli CPU.
- Licence : CreativeML OpenRAIL-M héritée de SD 1.5, restrictions d'usage à respecter ; termes Civitai de Lykon à vérifier avant usage commercial ou revente du modèle.
## Quand le choisir
- Petite machine, CPU seul, Mac 8 Go, ou premier test d'installation.
- Brouillons rapides, affiches simples, visuels où SD 1.5 suffit.
- Apprendre prompts et negative prompts sans attendre de longues générations.
- Pas quand le détail fin, le texte net ou les grandes résolutions natives sont exigés.
- Pas comme preuve que Z-Image ou SDXL tiendront sur la même machine.
## Mise en route
- Open Generative AI : Settings → Local Models, sd.cpp, télécharger Dreamshaper 8.
- Image Studio : bascule Local activée, aucune clé, aucun compte.
- Premier essai 512x512 pour valider moteur et vitesse avant de monter.
- Noter temps par step pour distinguer GPU Metal et repli CPU.
- Garder le fichier modèle identifié par nom et taille pour éviter les homonymes.
## Prompt et réglages
- Style SD 1.5 : sujet, style, lumière, composition, puis negative prompt ciblé.
- Steps autour des valeurs documentées ; plus de steps n'est pas toujours mieux.
- CFG modéré de départ, ajuster par petits pas à seed égale.
- Résolutions proches du natif SD 1.5, puis upscaling local Real-ESRGAN si besoin.
- Mains, texte et logos : vérifier visuellement, SD 1.5 y est fragile.
## Règles et limites
- Gratuit local sans filigrane ; licence du modèle toujours à respecter.
- Sortie pensée 720p maximum côté vidéo, image à la taille utile.
- Ne pas vendre ni redistribuer les poids sans relire les termes Lykon/Civitai.
- Résultat décevant : changer une variable à la fois, pas tout le prompt.
## Sources
- README officiel Open Generative AI, tableau sd.cpp et test SD 1.5, lu 2026-12-12.
- Cartes Dreamshaper 8 (Lykon) : licence OpenRAIL-M, lues via recherche 2026-12-12.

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
