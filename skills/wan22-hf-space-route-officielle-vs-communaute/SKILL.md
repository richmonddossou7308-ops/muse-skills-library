# Wan 2.2 sur Hugging Face Spaces — officiel vs communautaire (vérifié 13 déc. 2026)
## Verdict
- Il n'existe PAS de Space officiel Wan-AI actif pour TI2V-5B ni A14B T2V/I2V au 13 déc. 2026.
- Le Space officiel TI2V-5B existe mais est en pause ; la route en ligne réelle est communautaire ZeroGPU.
- Ne jamais présenter un Space communautaire comme « officiel Alibaba ».
## Spaces officiels Wan-AI (compte Wan-AI)
- TI2V-5B : https://huggingface.co/spaces/Wan-AI/Wan-2.2-5B — ouvert 28 juil. 2025 (README Wan-Video/Wan2.2), page HF lue 13 déc. 2026 : « This Space has been paused » (crawl 9 juin 2026, état live à revérifier avant promesse).
- S2V : https://huggingface.co/spaces/Wan-AI/Wan2.2-S2V — speech-to-video image+audio, 480P/720P, pas du I2V classique.
- Animate : https://huggingface.co/spaces/Wan-AI/Wan2.2-Animate — rapporté pausé/401 fin 2026 (source secondaire), à revérifier.
- Wan2.1 : https://huggingface.co/spaces/Wan-AI/Wan2.1 — ancienne génération, pas Wan 2.2.
- Aucun Space Wan-AI T2V-A14B / I2V-A14B trouvé dans les sources officielles consultées.
## Spaces communautaires utilisables (ZeroGPU)
- Référence I2V A14B : zerogpu-aoti/wan2-2-fp8da-aoti-faster (« Wan2.2 14B Fast », ~3,9k likes déc. 2026) — org zerogpu-aoti encadrée par des gens de HF (Charles Bensimon, Sayak Paul…), PAS Wan-AI. URL : https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster
- Variante lue dans le code : https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview (app.py lu 13 déc. 2026, crawl 9 déc.).
- TI2V-5B communautaires récents (0 like, non éprouvés) : Xaled/wan2-2-ti2v-5b, ABPro123/wan22-zerogpu — dernier avertit que la génération gratuite n'est pas garantie.
- Un Space communautaire peut changer de modèle/LoRA, dormir ou disparaître sans préavis : revérifier le jour même.
## Ce que ces Spaces servent réellement
- I2V A14B fp8 quantifié + LoRA Lightning 4-8 steps + compilation AoTI : ce n'est PAS le checkpoint officiel plein 50 steps.
- Le code r3gm charge même un merge tiers (TestOrganizationPleaseIgnore/WAMU_v2_WAN2.2_I2V_LIGHTNING), pas Wan-AI direct.
- Qualité/mouvement différents de l'officiel : le dire au client, ne pas vendre « Wan 2.2 officiel ».
- Aucun filigrane dans le code d'export lu (export_to_video direct) ; vérifier visuellement chaque sortie quand même.
- Vidéo muette : voix/musique ajoutées au montage, jamais découper la voix off mot à mot.
## Licence et droits
- Poids Wan 2.2 : Apache-2.0 (cartes Wan-AI), aucun droit revendiqué sur les sorties par Alibaba.
- Apache-2.0 ne couvre ni l'image d'entrée (droits du client/photo), ni les LoRA tiers du Space, ni les personnes filmées.
- Consentement réel exigé pour visage/voix d'une vraie personne, comme partout.
- Conditions HF et politique de contenu HF s'appliquent à l'upload sur le Space.
## Accès
- Navigateur sans compte : possible en théorie (ZeroGPU gratuit pour tous, doc HF), quota anonyme 2 min/jour, priorité basse.
- Compte HF gratuit : 5 min/jour, priorité moyenne. Aucun compte/paiement sans accord explicite de l'utilisateur.
- Upload = image envoyée sur l'infra HF et le Space d'un tiers : pas de visuel client sensible sans accord.
## Règles utilisateur
- Livrable 720p vertical 720x1280, clips 5 s enchaînés, aucun filigrane livré, jamais payer sans accord.
- Ces Spaces sortent au mieux 480x832 : upscale au montage à annoncer, jamais « 720p natif ».
- Place dans la chaîne gratuite : après Flow/Vids/LoreMotion, avant Movoa (file ~1 h) si quota restant ; sinon passer au suivant sans attendre.
## Procédure
1. Revérifier l'état du Space officiel Wan-2.2-5B le jour même ; s'il est réveillé, le préférer.
2. Sinon ouvrir zerogpu-aoti/wan2-2-fp8da-aoti-faster, vérifier qu'il est Running et pas en erreur.
3. Lire l'app.py du Space choisi avant tout upload client (modèle, LoRA, durée réservée, safety checker).
4. Générer UN clip test 5 s, mesurer quota consommé et temps réel.
5. Contrôler identité, mains, texte parasite, filigrane, résolution réelle avec ffprobe.
6. Annoncer : communautaire, fp8+Lightning, 480x832 upscalé, quota restant.
7. Si quota épuisé ou file longue : basculer Movoa/CogVideoX en ligne, ne pas créer de multi-comptes.
## Sources
- https://huggingface.co/spaces/Wan-AI/Wan-2.2-5B (lu 13 déc. 2026)
- https://huggingface.co/docs/hub/en/spaces-zerogpu.md (doc HF officielle)
- https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview/blob/main/app.py
- Cartes modèles Wan-AI/Wan2.2-TI2V-5B, Wan2.2-I2V-A14B (Apache-2.0)
## Checklist avant de promettre cette route
- État du Space vérifié le jour même (Running, pas pausé, pas en erreur de build).
- Propriétaire du Space identifié et annoncé : Wan-AI officiel ou communautaire nommé.
- Modèle réellement chargé lu dans app.py, LoRA et quantifications notés.
- Résolution et fps de sortie annoncés sans arrondi marketing.
- Quota ZeroGPU restant suffisant pour le nombre de plans promis.
- Accord utilisateur pour tout upload d'image client sur un Space tiers.
- Plan B chaîne gratuite nommé si le Space tombe pendant la production.
