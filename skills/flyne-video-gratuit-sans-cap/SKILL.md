# Flyne AI — route gratuite sans cap (vérifié 13 déc. 2026)
## Identité prouvée
- Produit : Flyne AI, plateforme image/vidéo/musique multi-modèles.
- Domaine officiel unique : https://flyne.ai/ (origine canonique déclarée
  dans https://flyne.ai/llms-full.txt, mis à jour 2026-12-12).
- Éditeur selon Conditions officielles (https://flyne.ai/terms-of-service/,
  lues 13 déc. 2026) : 6677 Tech Limited, Room A5, 7/F, Astoria Building,
  34 Ashley Road, Tsim Sha Tsui, Kowloon, Hong Kong.
- Anciennes mentions tierces : Hey Dream Tech Limited, même adresse HK
  (société incorporée 9 mars 2026 selon annuaires) : probable changement
  d'entité ou de nom ; retenir 6677 Tech Limited, source officielle récente.
- Homonymes à écarter : Fyne (fyne.io, toolkit Go), Flyte AI (flyteai.io,
  vols), FlyText. Tout domaine type flyne-*.com, flyneai.* non lié depuis
  flyne.ai = suspect, ne pas saisir compte ni paiement.
## Offre gratuite réelle (pages officielles lues 13 déc. 2026)
- Routes : https://flyne.ai/free-ai-video-generator/ ,
  https://flyne.ai/free-image-to-video/ ,
  https://flyne.ai/free-text-to-video/ ,
  https://flyne.ai/free-minimax-h3/ — même formulaire, historique local
  séparé par route et par navigateur (pas de bibliothèque cloud).
- Modèle : MiniMax H3. Sortie imposée : 5 s, 480p, 0 crédit.
- Ratios : 16:9, 9:16 (vertical, notre défaut), 1:1.
- « No total generation-count cap » : aucun plafond total du nombre de
  générations annoncé. Ce n'est PAS illimité en durée, résolution,
  simultanéité ni immédiateté (llms-full.txt le dit explicitement).
- Sans inscription, sans carte. Vérification (captcha) à compléter à la
  main avant chaque génération.
- Filigrane : « No Watermark » annoncé sur les pages vidéo gratuites.
  Vigilance : llms-full.txt indique un filigrane sur les téléchargements
  d'IMAGES des utilisateurs non payants ; vérifier les 4 coins du MP4
  exporté au premier clip et à chaque changement d'interface.
- Prompt obligatoire, 2 000 caractères max. Anglais recommandé.
- Image-to-video : exactement 2 images ordonnées (première, dernière
  frame) ; une seule image refusée. Voir skill flyne-deux-images.
- Audio : non promis sur le formulaire gratuit (le H3 payant annonce un
  son stéréo natif, ce n'est pas transférable). Vérifier la piste par
  ffprobe au premier clip ; prévoir voix off et sons ajoutés au montage.
- fps, taille max d'upload, formats acceptés, limite IP/concurrence :
  non publiés sur les pages lues. À relever au premier usage réel et
  consigner ; ne jamais contourner une limite rencontrée.
- File gratuite partagée : attente possible, états queued/generating/
  ready/failed. Un échec de statut ne prouve pas un échec de génération.
## Workflow pas à pas
1. Ouvrir la route gratuite, ratio 9:16, prompt anglais (voir skill prompt).
2. Texte seul, ou paire première/dernière frame préparée en 9:16.
3. Compléter la vérification à la main, générer, attendre la file.
4. Prévisualiser ; télécharger immédiatement (historique local fragile,
   dialogue de téléchargement avec propositions optionnelles à ignorer).
5. ffprobe : durée, résolution réelle (480p vertical attendu ~480x854,
   à mesurer, ne pas supposer), fps, audio présent ou non.
6. Frames début/milieu/fin + coins : filigrane, visage, mains, texte.
7. Upscale local vers 720x1280 (skill flyne-480p-vers-720p) si qualité ok.
8. Motion design, sous-titres et voix off par-dessus ; jamais de texte
   prix/contact généré dans le clip.
9. Itérer librement : le sans-cap sert aux variantes et rejets, garder
   seulement les clips validés, journaliser les prompts gagnants.
## Place dans la chaîne gratuite
Flow/Vids/LoreMotion d'abord pour le vertical natif 720p et l'audio ;
Flyne ensuite comme volume d'itération sans cap et secours quand les
quotas quotidiens sont épuisés (480p à upscaler, paire d'images requise) ;
avant Movoa si la file Flyne est courte (Movoa ~1 h/clip en gratuit) ;
CogVideoX en ligne pour l'horizontal. Si file interminable, filigrane
apparu ou qualité insuffisante après upscale : passer au suivant.

## Règles non négociables (utilisateur)
- Sortie livrée 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté, on passe au suivant.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Voix off gardée entière, jamais découpée mot à mot pour forcer la synchro.
- Aucun paiement, compte ou clé sans accord explicite ; quotas annoncés honnêtement.
- Aucun contournement : pas de bot, pas de rotation d'IP, pas de multi-comptes,
  pas de résolution de captcha automatisée (vérification faite à la main).
## Critères d'acceptation
- Frames extraites et inspectées (visage, mains, texte, 4 coins filigrane).
- Durée, résolution, fps, piste audio, poids mesurés par ffprobe avant annonce.
- Limite réelle dite : 480p natif upscalé, pas du 720p natif.
- Journal : date, route, prompt, paire d'images, file observée, verdict par clip.
