# Wan2GP vidéo locale
## Faits vérifiés
- Wan2GP, aussi appelé WanGP, de deepbeepmeep : installation séparée, non fournie dans Open Generative AI.
- Python + PyTorch sur GPU CUDA (NVIDIA) ou ROCm (AMD) ; pas de chemin MPS/Apple Silicon.
- Open Generative AI le pilote soit par dossier local, soit par son serveur MCP sur une autre machine.
- Poids téléchargés automatiquement au premier usage d'un modèle, selon le README officiel.
- Licence propre au projet (communautaire, pas simplement Apache) : relire le fichier licence du dépôt avant usage commercial ou hébergement payant ; chaque modèle garde sa licence.
## Connexion à Open Generative AI
- Même machine : Settings → Local Models → Wan2GP, indiquer le dossier, Save, puis Check.
- Check lance un test sec du type wgp.py --dry-run selon le README.
- Autre machine : serveur MCP WanGP, URL du panneau ; réseau de confiance seulement, auth/HTTPS selon sa doc.
- Le port Gradio web n'est pas une API utilisable ici, ne pas le confondre avec MCP.
- Mac seul : app desktop possible, inférence vidéo déportée sur machine GPU.
## Choisir un modèle vidéo
- Wan 2.1 1.3B : plus léger du tableau officiel, 480p, environ 8 Go VRAM.
- Wan 2.2 14B : 480p, lent sur GPU grand public ; I2V exige une image de départ.
- LTX-2 Distilled du tableau : 8 steps, 720p, autre classe de modèle.
- Modèle absent de la version Wan2GP installée : l'app l'indique avec la raison.
- Ne pas promettre 720p natif à un modèle documenté 480p ; upscaler ensuite si besoin.
## Règles utilisateur
- Vidéo finale 720p maximum, clips de 5 s pour montage long, image-to-video privilégié.
- Aucun filigrane local ; vérifier le fichier produit quand même.
- Gratuit sans compte sur sa machine ; GPU loué ou cloud = payant, accord explicite requis.
- Annoncer VRAM, temps estimé mesuré et espace disque avant un gros téléchargement.
## Dépannage
- Check échoue : dossier, Python du venv et version Wan2GP à vérifier dans cet ordre.
- VRAM insuffisante : modèle plus petit, résolution native, options mémoire de Wan2GP documentées.
- Lenteur extrême : vérifier que le GPU est bien utilisé, pas le CPU.
- Mise à jour : relire README et changelog, les noms de modèles évoluent.
- Ne jamais exposer le serveur MCP sur Internet sans authentification.
## Sources
- README officiel Open Generative AI, Engine 2 Wan2GP, lu 2026-12-12.
- Dépôt deepbeepmeep/Wan2GP cité par le guide FLAMME ; licence à relire sur place.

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
