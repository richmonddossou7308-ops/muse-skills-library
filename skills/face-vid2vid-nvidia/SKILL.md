---
name: face-vid2vid-nvidia
description: >-
  Research reference for NVIDIA face-vid2vid one-shot free-view talking-head synthesis from source image and driving motion. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when evaluating non-commercial NVIDIA research or its keypoint approach. Not for commercial production or impersonation.
---

# Face-Vid2Vid (NVIDIA)
## But
Synthèse talking-head one-shot free-view (CVPR 2021, Wang, Mallya, Liu, NVIDIA): image source pour l'apparence, vidéo de conduite pour le mouvement, représentation keypoints compacte décomposant identité et mouvement; visée visioconférence basse bande passante.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté. Refuser usurpation, contournement de détection, suppression de filigrane.
## Licence vérifiée — non commerciale
Page projet NVIDIA: codebase disponible pour usage non commercial, basé sur Imaginaire. Imaginaire: NVIDIA Software License, usage commercial via NVIDIA Research Inquiries. Ne pas appliquer la licence CC BY-NC-SA d'autres dépôts NVIDIA (ex. SPADE) à face-vid2vid sans lire le LICENSE exact du dépôt cloné.
## Prérequis et accès
- Code via Imaginaire / dépôt NVlabs face-vid2vid selon page projet; vérifier l'état actuel du dépôt avant toute installation, les anciens dépôts NVIDIA vid2vid sont dépréciés vers Imaginaire.
- Dataset TalkingHead-1KH: plus de 1000 heures, clips YouTube sous licences permissives selon page projet; métadonnées/scripts du dataset sous MIT avec citation, vidéos individuelles CC BY 3.0 de leurs auteurs. Ne pas confondre licence dataset et licence modèle.
- GPU NVIDIA + CUDA requis pour ce type de modèle; aucune VRAM minimale officielle relevée dans les sources consultées, ne pas en inventer.
## Méthode d'évaluation
1. Lire LICENSE/README du dépôt exact et noter la clause non commerciale.
2. Préparer source frontale nette et driving visage centré, poses variées si free-view visé.
3. Suivre le tutoriel Imaginaire du modèle plutôt que des forks non officiels; les réimplémentations tierces (ex. One-Shot Free-View) ont leurs propres poids/licences.
4. Tester rotation libre: yaw/pitch extrêmes, stabilité des dents et du fond.
5. Pour un livrable commercial, utiliser ce travail comme référence qualité et produire avec LivePortrait/EchoMimicV3 sous licence adaptée.
## Points de comparaison
- Free-view: contrôle d'angle de tête au-delà du driving, point fort historique.
- Keypoints compacts: pertinent pour streaming basse bande passante.
- Qualité 2021: en retrait face à LivePortrait 2024 et aux diffusions 2024-2026.
## Workflow 720p (recherche)
Évaluer en cadre 720p sans filigrane ajouté, journaliser licence non commerciale, ne pas publier en publicité.
## Pièges
- Forks avec poids MediaFire/Drive: provenance et licence incertaines.
- Dataset CC BY: attribution des vidéos sources si réutilisées.
- Ancienneté PyTorch/CUDA d'Imaginaire.
## Critères
Rotation libre crédible, identité stable, mouvement driving suivi.
## Limites
Non commercial, accès code/poids à revérifier, pas audio-driven.
## Sources
Page projet NVIDIA face-vid2vid, arXiv 2011.15126, README NVlabs/imaginaire.
## Dépannage détaillé
- Dépôt déprécié: suivre le pointeur Imaginaire du README officiel.
- Poids tiers douteux: écarter MediaFire/Drive non officiels.
- Rotation libre instable: angles progressifs, source plus frontale.
- Dataset confondu avec modèle: licences séparées à journaliser.
- CUDA ancien: environnement épinglé, GPU NVIDIA dédié.
- Qualité inférieure aux modèles 2024: usage référence, pas production.
- Demande commerciale: NVIDIA Research Inquiries ou autre modèle.
- Attribution dataset: CC BY des vidéos sources si réutilisées.
## Journal de production
- Noter licence non commerciale, dépôt exact, commit, tutoriel suivi.
- Archiver les angles yaw/pitch testés.
## Intégration
- Référence qualité free-view dans un comparatif de sélection.
- Production finale refaite sous licence adaptée.
- Aucune publication publicitaire depuis ce modèle.
- Tester aussi le retour à la pose neutre après rotation extrême.
- Comparer le même segment en LivePortrait pour mesurer l'écart réel.
- Ne pas utiliser les exemples du dataset comme visages de production.
