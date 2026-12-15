# CogVideoX en ligne uniquement (précision utilisateur 13 déc. 2026)
## Règle
CogVideoX = route hébergée réutilisable, jamais installation locale sur cette
machine, jamais candidat CPU. Poids locaux 13,8-22 Go et T5-XXL 9,5 Go écartés
définitivement pour ce poste, même quantifiés INT8/offload.
## Plateformes officielles et quasi-officielles
1. Zhipu Qingying (chatglm.cn/video) : produit officiel Zhipu dont CogVideoX est
   la version open source. Gratuit annoncé illimité au lancement, file d'attente,
   clips ~5 s, filigrane en gratuit non retirable ; membre ~19 CNY/mois priorité
   et retrait filigrane (vérifié 2026-08-06, à relire). Compte requis.
   Droits commerciaux du gratuit Ying : aucun texte officiel vérifiable trouvé,
   ne pas supposer ; l'API développeur CogVideoX est une autre ligne produit.
2. Hugging Face Space THUDM/CogVideoX-5B-Space : démo officielle académique,
   T2V/I2V, prompt anglais, file GPU partagée, super-résolution 720x480 vers
   1440x960 et interpolation 8 vers 16 fps (RIFE+Real-ESRGAN dans la démo).
   Usage recherche/expérimental annoncé ; quota ZeroGPU visiteur selon compte.
3. ModelScope studio ZhipuAI/CogVideoX-5b-demo : démo alternative si file HF longue,
   compte ModelScope possible, mêmes limites modèle.
4. API Zhipu Open Platform (bigmodel.cn) : CogVideoX développeur, clé + facturation,
   scénarios pub/short video annoncés ; seulement avec accord explicite paiement/clé.
5. Wrappers tiers (Replicate, fal, sites CogVideoX.*) : prix/filigrane variables,
   vérifier export réel avant tout usage client, jamais promettre gratuit.
## Limites modèle à annoncer
- 2B/5B/5B-I2V : 720x480 imposé, 49 frames, 6 s, 8 fps natif, prompt anglais
  détaillé long (≤226 tokens), aucun audio. 1.5-5B : 1360x768, 16 fps, 5/10 s.
- Vertical 720x1280 : recadrage/upscale nécessaire, perte nette ; préférer Flow/Vids
  pour vertical natif, CogVideoX en ligne pour plan horizontal/décor/test prompt.
- 8 fps natif saccadé : RIFE local x3 vers 24 fps après téléchargement si retenu.
- Texte/prix/visage fidèle : faibles, compositing motion design par-dessus.
## Filigrane et droits, décision
- Qingying gratuit filigrané = test seulement, jamais livrable (règle utilisateur).
- Space HF sans filigrane visible rapporté mais usage académique : pas de pub
  commerciale sans relire licence 5B (enregistrement, ≤1M visites/mois, droit chinois).
- 2B Apache-2.0 ne couvre pas 5B ; ne pas mélanger les licences par famille.
## Déroulé réutilisable
1. Prompt anglais long détaillé : sujet, action unique, caméra, lumière, style.
2. Générer en ligne, noter plateforme, compte, file, filigrane vu à l'export.
3. Télécharger, ffprobe, frames coins pour filigrane, QC mouvement.
4. RIFE/upscale local si retenu, conformage 720p, motion design, voix off séparée.
5. Si filigrane ou droits flous : basculer Flow/LoreMotion/Vids/Movoa, pas rogner logo.
## Place dans la chaîne gratuite
Après Flow/LoreMotion/Vids (vertical, audio, sans filigrane), avant Movoa si
plan horizontal acceptable et file courte ; jamais en remplacement promis
d'un clip vertical client.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté, on passe au suivant.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Voix off gardée entière, jamais découpée mot à mot pour forcer la synchro.
- Aucun paiement, compte ou clé sans accord explicite ; quotas annoncés honnêtement.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM, aucun GPU, RAM libre souvent 0,6-2 Go sous charge.
## Critères d'acceptation
- Frames extraites et inspectées (visage, mains, texte, coins filigrane), pas un verdict sur vignette.
- Durée, résolution, fps, poids fichier et loudness mesurés par ffprobe avant annonce.
- Limite réelle dite avant livraison : natif ou upscalé, mesuré ou estimé, quota consommé.
- Journal reproductible : modèle, quantification, seed, prompt, temps, verdict par clip.
## Journal à tenir
- Date, projet, plan, fonction demandée (T2V/I2V/audio/portrait/interpolation/pub) en une ligne.
- Outil exact, palier, quota consommé, image de départ versionnée.
- Temps de calcul réel et RAM pic si mesurables, échecs et motif exact.
- Fichier livré : nom, durée, résolution, poids, loudness.
## Sources et vérification
- Relire la source officielle le jour même : licence, poids, prérequis, quota changent vite.
- Dater tout chiffre et dire où il a été lu ; ne jamais transformer un blog en promesse.
- Pack complet toujours : diffusion + encodeur texte + VAE + activations, pas le seul GGUF vitrine.
- En cas de contradiction, annoncer la fourchette et le test qui tranche.

## Mise à jour lot A — 13 déc. 2026 (vérifié sources officielles)
- API officielle Zhipu BigModel (docs.bigmodel.cn, page prix) :
  CogVideoX-Flash GRATUIT, CogVideoX-2 0,5 ¥/vidéo (batch 0,25 ¥),
  CogVideoX-3 1 ¥/vidéo ; Z.ai international : cogvideox-3 0,20 $/vidéo,
  POST api.z.ai/api/paas/v4/videos/generations, 5/10 s, 30/60 fps,
  tailles 720x1280/1280x720/1080x1920/4K, prompt ≤512 car., image ≤5 Mo,
  première+dernière frame, audio optionnel. Compte + clé indispensables ;
  aucun compte créé sans l'utilisateur, clé via coffre sécurisé seulement.
- Meilleure route gratuite sans filigrane : (1) sans compte, HF Space
  THUDM/CogVideoX-5B-Space I2V 720x480 6 s 8 fps puis upscale+RIFE local ;
  (2) avec compte gratuit utilisateur, CogVideoX-Flash API (concurrence
  limitée, filigrane non annoncé — vérifier au 1er export).
- fal.ai cogvideox-5b : endpoint rapporté retiré 7 nov. 2026 (404), écarté.
- Replicate thudm/cogvideox-t2v ~0,34 $/run, -i2v ~0,48 $/run : payant.
- SiliconFlow : crédits inscription rapportés 1 $/14 ¥, CogVideoX au
  catalogue vidéo non confirmé — vérifier avant de promettre.
- Use when: clip CogVideoX hébergé 5 s I2V/T2V, test prompt, plan horizontal
  ou vertical via API -3. Not for: installation locale, poids GGUF CPU,
  livrable commercial depuis démo académique sans relire licence 5B.
