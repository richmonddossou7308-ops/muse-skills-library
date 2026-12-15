# LoRA Mochi 1, licence et usage commercial

## Licence exacte vérifiée
- Model card Hugging Face genmo/mochi-1-preview : license apache-2.0.
- README officiel : modèle publié sous licence Apache 2.0 permissive.
- Apache-2.0 autorise usage, copie, modification, distribution et usage commercial.
- Obligations : conserver licence et notices, indiquer les modifications, pas d'usage des marques Genmo.
- Aucune redevance et aucun filigrane imposés par la licence.
- Ceci n'est pas un avis juridique ; pour un gros contrat client, faire relire les notices du dépôt utilisé.

## Ce que la licence ne donne pas
- Pas de GPU gratuit : le calcul local ou loué reste à la charge de l'utilisateur.
- Pas de garantie qualité : checkpoint research preview, 480p, déformations possibles.
- Pas de droits sur les personnes, marques ou oeuvres décrites dans un prompt : vérifier séparément.
- Le playground hébergé Genmo relève de ses conditions propres, distinctes des poids Apache-2.0.
- Les builds communautaires FP8/GGUF gardent leurs notices propres à vérifier.

## Fine-tuning LoRA officiel
- Genmo annonce un entraînement LoRA possible sur une seule H100 ou A100 80 Go.
- C'est un chemin datacenter : 80 Go VRAM, RAM système large, disque rapide, dataset vidéo propre.
- Objectif réaliste : style, sujet récurrent ou mouvement signature, pas réentraîner le modèle complet.
- Préparer des clips courts cohérents, captions anglaises précises, droits d'usage vérifiés sur chaque vidéo.
- Frames d'entraînement en multiples compatibles, par exemple incréments de 6 plus 1 selon l'outil.
- Évaluer sur prompts témoins avant et après LoRA, même seed, pour prouver le gain.

## Commandes de principe sur machine 80 Go
```bash
git clone https://github.com/genmoai/models
cd models
pip install uv
uv venv .venv
source .venv/bin/activate
uv pip install -e . --no-build-isolation
nvidia-smi
```
- Suivre ensuite le README du dossier fine_tuner du dépôt cloné, version exacte téléchargée.
- Ne pas lancer ces commandes sur la machine Muse sans GPU ; clone git d'ailleurs bloqué par authentification le 12 déc. 2026.
- Télécharger les poids seulement sur la machine d'entraînement, jamais en double sur disque lent.

## Dataset et qualité
- Viser des plans photoréalistes stables, un sujet par clip, peu de texte incrusté.
- Retirer filigranes, logos tiers et visages sans autorisation avant entraînement commercial.
- Captions décrivant action, caméra et décor, dans le style des prompts d'inférence.
- Garder un jeu de validation séparé pour détecter surapprentissage et déformations.
- Documenter provenance du dataset pour les clients qui demandent la traçabilité.

## Livraison commerciale conforme aux règles utilisateur
- Générer en 480p natif, upscaler en 720p, aucun filigrane, annoncer la chaîne honnêtement.
- Conserver prompt, seed, version des poids et LoRA utilisé pour chaque livrable.
- Vérifier mains, visages et cohérence avant envoi ; preview égale contrôle renforcé.
- Prix client : facturer temps GPU, sélection des prises et montage, pas un illimité gratuit.

## Sources officielles
- https://huggingface.co/genmo/mochi-1-preview/blob/main/README.md
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/mochi

## Registre de conformité à conserver
- URL et date de consultation de la model card Apache-2.0.
- Hash ou nom exact des poids et du LoRA utilisés.
- Provenance et droits de chaque vidéo du dataset.
- Prompt, seed et réglages de chaque clip livré.
- Mention des modifications apportées au modèle ou aux poids.
- Copie de la licence Apache-2.0 dans le dossier du projet.
- Validation visuelle signée avant envoi client.
- Aucune marque Genmo utilisée comme argument commercial sans autorisation.
