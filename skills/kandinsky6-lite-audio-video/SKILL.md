---
name: kandinsky6-lite-audio-video
description: >-
  Kandinsky 6.0 Video Lite (3B, MIT) : plus petit modèle ouvert vidéo+audio natif synchronisé (44 kHz, lip-sync, 5 s), mais GPU 16 Go VRAM minimum officiel et ~27,8 Go de poids avec encodeur texte. Use when choosing a future GPU for native audio-video or comparing LTX-2.5/MiniMax H3 licences. Not for CPU machines, not for this Muse VM (aucun GPU, 7,8 Go RAM). Personnes réelles : consentement documenté uniquement.
---
# Kandinsky 6.0 Video Lite — audio natif le plus léger, toujours GPU
## Faits vérifiés (13 déc. 2026, sources officielles/rapport technique relayés)
- Lite 3B (transformer 3,18B) / Pro 29B, sortie 5 s, 121 frames, 24 fps, audio 44 kHz généré dans la même passe, lip-sync inclus ; texte ou première image.
- Licence MIT code + poids, sans seuil de revenus ni exclusion territoriale (contrairement LTX-2.x Community <10 M$ et MiniMax H3 excluant USA/UE/UK/Corée du Sud).
- Piège taille : l'encodeur texte Qwen2.5-VL 8,29B (16,6 Go) s'ajoute au générateur ; pack Lite complet ~27,8 Go disque, distillé 10 steps ~27 Go.
- Matériel officiel : preset 16 Go VRAM minimum (testé RTX 5060 Ti 16 Go, ~174 s/clip SD distillé ; RTX 4090 ~68 s) avec block offloading vers RAM système ; pic pleine précision Lite ~43,5-44,8 GiB. Aucun mode CPU officiel.
## Verdict machine Muse (4 cœurs, 7,8 Go RAM, aucun GPU)
Impossible : poids seuls = 3,5x la RAM totale. Ne rien télécharger. Voies réelles ici : hébergé gratuit sans filigrane (Flow Veo Lite/Omni, LoreMotion H3) pour l'audio natif ; local = muet + voix + animation portrait CPU (voir audio-sync-cpu-pipeline-honnete).
## PC à viser si achat
16 Go VRAM + 32 Go RAM minimum pratique (offload), 24 Go VRAM + 64 Go RAM confortable. À VRAM égale, Lite MIT est le choix audio natif le plus propre juridiquement ; LTX-2.5 demande plus gros et licence communautaire.
## Consentement
Visage/voix d'une personne réelle : consentement documenté écrit avant génération ; jamais d'usurpation ni de contournement de détection. Sorties 720p par défaut, aucun filigrane livré.

## Comparaison audio natif ouvert (13 déc. 2026)
- Kandinsky 6.0 Lite : 3B, MIT, 16 Go VRAM, pack ~27,8 Go.
- Kandinsky 6.0 Pro : 29B, MIT, même preset 16 Go par offload mais
  ~58 GiB de mémoire processus rapportés, pack ~90 Go, dépôt principal gated.
- LTX-2.5 : 22B, licence LTX-2.x Community, pack distilled ~66 GiB, gated HF.
- MiniMax H3 : 33B, licence communautaire excluant USA/UE/UK/Corée du Sud,
  pack quantifié minimum ~42,5 Go.
- Wan 2.2 / HunyuanVideo-1.5 / CogVideoX / Mochi : muets, hors sujet audio natif.
- Conclusion licence : Kandinsky est le seul audio natif ouvert sans seuil
  de revenus ni exclusion territoriale connus à cette date.
- Conclusion matériel : aucun ne descend sous 16 Go VRAM en officiel.

## Workflow sur futur PC GPU 16 Go
1. Vérifier VRAM, RAM système (>=32 Go) et disque libre (>=60 Go).
2. Télécharger la variante Lite distillée 10 steps, pas Pro.
3. Prompt court, une action, un dialogue court par clip de 5 s.
4. Contrôler langue réellement générée, chiffres et noms propres à l'écoute.
5. Si voix de marque imposée : générer muet ou retirer l'audio natif,
   poser la voix off entière, ne jamais superposer deux voix.
6. Export 720x1280, aucun filigrane, loudnorm, sous-titres vérifiés.
7. Journaliser modèle, variante, seed, licence et consentements.

## Pièges
- Le « 3B » ne compte pas l'encodeur texte 8,29B : budgéter le pack complet.
- Offload 16 Go déplace le coût vers la RAM et le temps, il ne le supprime pas.
- Super-résolution Full HD = bundle séparé, disque supplémentaire.
- Audio natif peut glisser vers une autre langue : écouter chaque clip.
- Ne pas promettre ce modèle sur la VM Muse actuelle, même « en petit ».

## Décision résumée
- Audio natif exigé aujourd'hui : hébergé gratuit sans filigrane.
- Audio natif local demain : Kandinsky Lite sur GPU 16 Go, licence MIT.
- Sur CPU actuel : assemblage muet + voix, synchro assumée comme telle.
