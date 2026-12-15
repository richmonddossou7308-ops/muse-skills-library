# Wan 2.2 vs LTX-2.5 — arbitrage chiffré
## Tableau vérifié le 12 déc. 2026 (sources officielles)
| Critère | Wan 2.2 TI2V-5B | Wan 2.2 A14B/S2V/Animate | LTX-2.5 22B distilled |
|---|---|---|---|
| Licence poids | Apache-2.0 | Apache-2.0 | Community, gratuit <10 M$ CA |
| Téléchargement | ~34 Go, libre | 49-126 Go, libre | ~66 GiB, gated (compte HF) |
| VRAM officielle | 24 Go (4090) | 80 Go mono-GPU | aucun minimum publié |
| VRAM réaliste quantifié | 8-16 Go ComfyUI | 24-48 Go + 64 Go RAM | ~32 Go fp8+offload (estimation) |
| Audio | muet | muet (S2V = audio en entrée) | vidéo+audio synchronisés natifs |
| Sortie règle maison | 704x1280, 24 fps, 5 s | 720x1280, ~5 s | 720x1280, 24 fps, 121 frames |
| Temps officiel | <9 min/clip GPU grand public | non publié | non publié |
## Corrections des affirmations courantes
- « Meilleur open source global » : non prouvé. Wan revendique la tête de son Wan-Bench 2.0 maison ; LTX revendique la première fondation audio-vidéo DiT. Aucun classement indépendant unique ne tranche selon tâche, langue, audio et licence. Choisir par contrainte, pas par slogan.
- « Coût nul en local » : faux. Licence gratuite, mais carte 24-80 Go, RAM, NVMe, électricité et minutes GPU par clip (jusqu'à ~9 min officielles pour 5 s TI2V-5B) sont le vrai prix ; un clip raté se paie en temps.
- « Audio synchronisé » : vrai pour LTX-2/2.3/2.5 seulement ; faux pour LTX-Video 0.9.x et pour Wan 2.2 T2V/I2V/TI2V/Animate (muets). S2V consomme un audio, il n'en génère pas la bande-son.
- « LTX-2.5 inventé par les comparatifs » : faux, sorti le 11 août 2026 chez Lightricks, poids gated réels.
## Quel PC viser selon le besoin
- Pubs 720p muettes + voix off imposée (Bella) : 24 Go VRAM + 32-64 Go RAM + NVMe 1 To → Wan TI2V-5B officiel, A14B quantifié lent en bonus.
- Dialogue/ambiance générés avec l'image, multi-shot : 32 Go VRAM minimum réaliste + 64 Go RAM → LTX-2.5 distilled fp8, compte HF à accepter.
- Budget serré 12-16 Go VRAM : TI2V-5B quantifié ComfyUI ou LTX 0.9.8 2B legacy ; pas de LTX-2.5, pas d'A14B officiel.
- Machine Muse actuelle (0 GPU, 7,8 Go RAM) : aucun des deux ; hébergé gratuit sans filigrane enchaîné + motion design local en attendant le PC.
## Procédure d'achat/location
1. Lister 3 clips types (produit, présentateur, dialogue) et le temps acceptable par clip.
2. Tester sur GPU loué à l'heure avant achat, mêmes prompts/seeds, mesurer temps et pic VRAM.
3. Budgéter disque : un seul écosystème à la fois (34-126 Go Wan ou 66 GiB LTX) plus cache et sorties.
4. Valider licence et gating avant de promettre un livrable client.
## Sources officielles
- https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B ; Wan-Video/Wan2.2 GitHub
- https://github.com/Lightricks/LTX-2 ; https://github.com/Lightricks/LTX-Video

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré ; un outil gratuit filigrané est écarté.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine Muse de référence : 4 cœurs partagés, 7,8 Go RAM (~0,6-2 Go libres mesurés), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » ni « coût nul » : licence gratuite, mais GPU, électricité et minutes de calcul restent à charge.

## Procédure de validation avant livraison
1. Écrire le livrable en une phrase : sujet, action unique, durée 5 s, format vertical 720p.
2. Vérifier la machine réelle visée : VRAM, RAM système, disque libre, version CUDA/PyTorch.
3. Relire la licence du checkpoint exact et noter sa date dans le dossier projet.
4. Télécharger depuis la source officielle uniquement, vérifier la taille du pack avant lancement.
5. Générer un clip test court avec seed fixe et prompt noté, jamais une série d'emblée.
6. Mesurer temps réel, pic VRAM et RAM du clip test ; extrapoler la série avec ces chiffres.
7. Contrôler image par image : identité, mains, texte parasite, filigrane, débordement.
8. Contrôler l'audio s'il existe : langue, synchro, niveau ; sinon ajouter la voix au montage.
9. Comparer au brief : produit entier visible, action lisible sans le son, sous-titres au montage.
10. Si le clip échoue deux fois au même endroit, changer d'angle ou de modèle, pas seulement de seed.
11. Exporter en 720p H.264, vérifier durée et résolution avec ffprobe avant envoi.
12. Archiver prompt, seed, modèle, quantification et temps de calcul avec le fichier livré.
13. Annoncer honnêtement ce qui est natif, upscalé, quantifié ou hébergé dans le compte rendu.
14. Ne jamais promettre un délai de série sans le temps mesuré du clip test.
15. En cas d'OOM : réduire résolution ou frames, activer offload, puis seulement changer de quantification.
16. Garder un plan B motion design local si le GPU ou le quota tombe pendant la production.
17. Noter la version exacte du dépôt cloné (commit) pour reproduire le résultat.
18. Séparer poids, cache et sorties sur le disque pour ne pas saturer le système.
19. Tester la lecture du fichier final sur téléphone avant de le déclarer livrable.
20. Si un chiffre matériel vient d'un comparatif, le revérifier sur la source officielle.
21. Conserver les clips ratés utiles comme contre-exemples de prompt, pas comme livrables.
22. Clore par un compte rendu chiffré : modèle, licence, temps, résolution, réserves.
