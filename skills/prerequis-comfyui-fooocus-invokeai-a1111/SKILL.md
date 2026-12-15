# Prérequis honnêtes ComfyUI/Fooocus/InvokeAI/A1111 sans installer
Machine de référence Muse : 4 cœurs partagés, 7,8 Go RAM, aucun GPU. Mesure locale vérifiée (guide FLAMME, 2026-12-12) : sd.cpp + DreamShaper 8 LCM Q4, 512×512, 8 min 15 s, RSS 1,64 Go. Z-Image impossible en RAM sur cette machine, vidéo Wan GPU-only prouvé, Muapi payant. Biela : 1 vidéo/mois même en payant, images 20–140/mois selon plan. Règles maison : sortie vidéo 720p maximum, aucun filigrane accepté, aucun paiement/compte/clé sans accord explicite, consentement des personnes représentées.
## Chiffres publiés (vérifiés 2026-12-12, sources secondaires citant les docs officielles)
- ComfyUI : grands modèles dès 4 Go VRAM + 8 Go RAM avec offload/streaming ; CPU possible mais lent.
- Fooocus : base RTX 4 Go VRAM + 8 Go RAM ; CPU-only exige beaucoup plus de RAM et reste très lent ; SDXL uniquement, maintenance réduite.
- InvokeAI : SD 1.5 dès 4 Go VRAM/8 Go RAM ; SDXL 8/16 ; FLUX.1 10 Go VRAM/32 Go RAM.
- AUTOMATIC1111 : GPU 4 Go supporté (rapports 2 Go), NVIDIA recommandé, Python 3.10.6 + git.
## Verdict machine de référence (aucun GPU, 7,8 Go)
- Aucune de ces UI ne donnera une génération diffusion utilisable ici ; sd.cpp CPU SD 1.5 reste la voie locale.
- Ne pas installer « pour essayer » : poids de plusieurs Go, temps perdu, RAM insuffisante pour SDXL/FLUX.
- Si GPU futur : ComfyUI pour pipelines, InvokeAI pour canvas, Fooocus simplicité SDXL, A1111 extensions.
## Sources
- Comparatifs citant docs officielles des quatre projets, lus 2026-12-12 ; re-vérifier le README officiel avant toute installation future.


## Procédure pas à pas — Prérequis honnêtes ComfyUI/Fooocus/InvokeAI/A1111 sans installer
1. Écrire l'objectif du livrable en une phrase : usage, format, deadline, public.
2. Lister les contraintes dures : 720p maximum, aucun filigrane, consentement, budget zéro sans accord.
3. Identifier la machine ou le service réel visé, pas une machine imaginaire.
4. Vérifier la source officielle du fait qui décide (licence, quota, prérequis, réglage).
5. Faire un test unitaire petit et chronométré avant toute série.
6. Inspecter le fichier produit réel : dimensions, coins pour filigrane, zoom sur zones critiques.
7. Consigner modèle, réglages, seed si disponible, temps et décision dans le manifeste.
8. Comparer au critère d'acceptation écrit à l'étape 1, pas à une impression vague.
9. Si échec : changer une seule variable, re-tester, noter l'écart.
10. Livrer avec limites écrites : natif ou upscalé, mesuré ou estimé, quota consommé.
## Erreurs fréquentes
- Promettre un volume avant d'avoir mesuré le temps unitaire ou vérifié le quota.
- Confondre licence des poids, conditions du service et droits sur la sortie.
- Juger sur vignette ou page marketing au lieu du fichier exporté réel.
- Mélanger modèles, quantizations ou réglages au milieu d'une série cohérente.
- Oublier le consentement d'une personne réelle utilisée en référence.
- Présenter un upscale comme une résolution native.
- Engager un paiement, un compte ou une clé sans accord explicite préalable.
## Signaux d'alerte — arrêter et re-vérifier
- Filigrane visible sur l'export test du plan gratuit.
- Quota mensuel inférieur au nombre de livrables promis.
- RAM ou VRAM requise supérieure à la machine disponible.
- Licence non-commerciale alors que le livrable est client ou vendu.
- Défaut mains/texte/visage dans la zone focale après deux régénérations.
- Temps mesuré incompatible avec la deadline annoncée.
## Livrable attendu
- Fichier final inspecté, dimensions et format vérifiés par l'outil (ffprobe/identify).
- Manifeste ou registre à jour, retrouvable depuis le nom du fichier.
- Conclusion courte : ce qui est prouvé, ce qui reste estimé, plan B si quota/machine lâche.


## Notes de terrain machine de référence
- 4 cœurs partagés : toute mesure varie selon la charge des autres processus ; re-mesurer si écart inexpliqué.
- 7,8 Go RAM sans GPU : fermer les gros processus avant génération ou upscale lourd.
- Sortie vidéo plafonnée à 720p par règle maison, même si un service propose plus.
- Aucun filigrane toléré : un export filigrané est un échec, pas un livrable dégradé.
- Les quotas gratuits et plans changent : dater chaque vérification de service.
- En cas de doute licence ou consentement, suspendre la livraison et demander.

## Checklist avant de conclure
- Fait chiffré sourcé ou mesuré localement, jamais estimé présenté comme mesuré.
- Licence du modèle et conditions du service distinguées.
- Filigrane vérifié sur le fichier réel, pas sur la page marketing.
- Résolution finale 720p maximum côté vidéo.
- Consentement des personnes réelles représentées confirmé.
- Aucun paiement, compte ou clé engagé sans accord explicite.
- Limites et plan B écrits dans la conclusion.
