# Open Generative AI — studio
## Ce que c'est
- Application studio image/vidéo de Anil-matcha/Open-Generative-AI, licence MIT vérifiée sur le dépôt officiel (lu 2026-12-12).
- Deux voies très différentes cohabitent : inférence locale dans l'app desktop, et modèles en ligne via Muapi.
- L'app et les modèles locaux coûtent 0 € ; les modèles en ligne passent par une clé Muapi facturée par Muapi.
- Ne jamais présenter l'ensemble comme « tout gratuit » : seuls le local et le code le sont.
- La version hébergée web utilise toujours les API cloud ; le local est réservé à l'app desktop.
## Choisir le fichier d'installation
- Windows x64 : installeur .exe ; SmartScreen peut avertir car non signé — « Informations complémentaires » puis « Exécuter quand même », seulement si la source est le dépôt officiel.
- Mac Apple Silicon M1-M4 : .dmg arm64 ; Mac Intel : l'autre .dmg.
- Linux : .AppImage ou .deb selon la release ; vérifier la page Releases officielle du moment.
- Mac non notarisé : Gatekeeper bloque au premier lancement ; le README documente le retrait de quarantaine et clic droit Ouvrir.
- Ne jamais télécharger depuis un miroir tiers promettant la même app.
## Les deux moteurs locaux
- sd.cpp intégré : images seulement, même machine, CPU partout, Metal Apple Silicon, CUDA/Vulkan/ROCm Linux/Windows.
- Wan2GP : installation séparée par l'utilisateur, Python/PyTorch, GPU CUDA ou ROCm, vidéo et gros modèles image.
- Configuration commune : Settings → Local Models.
- Sur Mac seul, la vidéo locale Wan2GP ne tourne pas (pas de chemin MPS) : autre machine GPU via MCP, ou modèles en ligne payants.
- Si l'app demande une clé API et que l'objectif est local, ignorer : elle ne sert qu'au cloud Muapi.
## Règles utilisateur à appliquer
- Sortie vidéo visée 720p maximum, jamais HD au-delà sans demande ; aucun filigrane accepté.
- Préférer gratuit sans compte : donc local d'abord, Muapi seulement avec accord explicite nommant le paiement.
- Clips courts de 5 s pour les longs montages, image-to-video quand le modèle le permet.
- Annoncer avant génération : moteur, modèle, taille téléchargée, VRAM/RAM requise, coût (0 € local).
## Dépannage honnête
- Images lentes sans GPU puissant : normal, passer au modèle SD 1.5 le plus léger.
- Z-Image sur Mac 8 Go : risque de blocage système documenté ; rester sur SD 1.5.
- Moteur sd.cpp Windows qui ne démarre pas : Repair Engine dans Settings → Local Models.
- Étape qui ne marche plus : relire le README officiel, les outils évoluent vite.
- Vérifier le fichier produit (durée, résolution, filigrane) avant d'annoncer un succès.
## Sources
- README officiel github.com/Anil-matcha/Open-Generative-AI, section Local Model Inference, lu 2026-12-12.
- Guide FLAMME fourni par l'utilisateur, vérifié 12 décembre 2026 selon son texte.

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
