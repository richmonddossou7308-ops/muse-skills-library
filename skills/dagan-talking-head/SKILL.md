---
name: dagan-talking-head
description: >-
  Research-only DaGAN depth-aware talking-head generation from a source image and driving video. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when studying CVPR 2022 depth-aware reenactment non-commercially. Not for commercial ads, audio-only speech, or impersonation.
---

# DaGAN — Depth-Aware Talking Head
## But
Génération talking-head consciente de la profondeur (CVPR 2022, Hong et al., HKUST/Alibaba Cloud): géométrie faciale dense 3D auto-supervisée pour transférer pose/expression d'une vidéo de conduite vers une image source. Implémentation inspirée de FOMM selon README.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée — non commerciale
LICENSE.md: Creative Commons Attribution-NonCommercial 4.0 (CC BY-NC 4.0); GitHub peut afficher NOASSERTION car la licence n'est pas détectée automatiquement. Le README demande d'écrire aux auteurs pour collaboration commerciale. Donc: recherche/éducation non commerciale seulement, attribution requise, pas de pub client.
## Prérequis réels
- Python >= 3.7 (Anaconda/Miniconda recommandé), PyTorch >= 1.7, NVIDIA GPU + CUDA optionnel selon README, Linux optionnel.
- Version clean sans extensions CUDA custom selon README.
- Checkpoints: face depth network + DaGAN via OneDrive personnel lié dans le README (pas dans le dépôt); vérifier provenance, ne pas redistribuer.
- Dernier commit rapporté 2023-12-04: code de recherche figé, épingler l'environnement.
## Méthode
1. Lire le README du dépôt harlanhong/CVPR2022-DaGAN pour la commande de démo exacte de la version clonée; ne pas inventer de flags.
2. Préparer source carrée visage centré et driving carré même échelle, comme FOMM.
3. Charger le checkpoint depth + checkpoint DaGAN correspondant au domaine (VoxCeleb2 pour le modèle depth 50 couches publié selon README).
4. Test court, comparer à FOMM/TPSMM sur grandes poses où la profondeur doit aider.
5. Si le résultat sert un livrable, basculer vers un modèle sous licence commerciale (LivePortrait sans InsightFace, EchoMimicV3) et refaire le rendu.
## Paramètres à documenter
- Config dataset/checkpoint utilisés, résolution d'entrée, mode relatif/absolu si exposé par le script de démo.
- Seed et versions PyTorch/CUDA, car les vieilles dépendances changent les résultats.
- Toute modification du code: attribution CC BY-NC et indication des changements.
## Workflow 720p (recherche)
Composer le résultat dans un cadre 720p pour évaluation seulement, sans filigrane ajouté, en gardant la mention non commerciale dans le journal de production.
## Pièges
- Croire le badge MIT de certains annuaires: le fichier LICENSE.md CC BY-NC fait foi.
- Poids OneDrive indisponibles ou non vérifiables: bloquer plutôt que télécharger d'un miroir inconnu.
- Cartoon sample du README: ne pas généraliser aux visages réels.
## Critères
Pose 3D suivie, moins d'écrasement du visage en rotation que FOMM, identité préservée.
## Limites
Non commercial, ancien, pas d'audio, poids hors dépôt.
## Sources
README et LICENSE.md harlanhong/CVPR2022-DaGAN, CVPR 2022.
## Dépannage détaillé
- Poids OneDrive inaccessibles: bloquer, ne pas prendre de miroir inconnu.
- Depth checkpoint incompatible: paire depth/DaGAN du même domaine VoxCeleb2.
- Rotation écrasée: comparer FOMM, vérifier le réseau depth chargé.
- Environnement PyTorch ancien: conteneur épinglé, versions notées.
- Résultat cartoon différent du réel: valider sur visage réel consentant.
- Attribution oubliée: crédit CC BY-NC dans toute diffusion non commerciale.
- Demande client commerciale: refuser DaGAN, basculer modèle licencié.
- Fond déformé: source fond simple, marge autour de la tête.
## Journal de production
- Noter licence CC BY-NC 4.0, source des poids, commit, versions.
- Marquer tout export recherche non commerciale.
## Intégration
- Usage étude comparative uniquement dans un pipeline de sélection.
- Refaire tout plan retenu avec un modèle commercialement utilisable.
- Ne jamais livrer un export DaGAN en publicité.
