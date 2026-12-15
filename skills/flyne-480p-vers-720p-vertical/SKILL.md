# Flyne 480p -> 720p vertical (vérifié 13 déc. 2026)
## Point de départ honnête
- Flyne gratuit = 480p natif, 5 s, 9:16 (dimensions exactes à mesurer
  par ffprobe, vertical attendu autour de 480x854).
- Livrable utilisateur = 720x1280. L'upscale ne crée pas le détail
  absent : annoncer « 480p upscalé », jamais « 720p natif ».
- Décision qualité par clip : netteté visage/produit, texte absent,
  mouvement propre. Si insuffisant : régénérer Flyne (sans cap) ou
  basculer Flow/Vids/LoreMotion en natif.
## Chaîne locale (machine sans GPU, outils déjà installés)
1. ffprobe du clip téléchargé : résolution, fps, durée, audio.
2. Extraction frames PNG (ffmpeg) dans un dossier de travail du projet.
3. Real-ESRGAN ONNX CPU (installé, workspace/tools/) en x2 sur les
   frames, ou modèle anime seulement si source dessinée ; photo et
   produit = modèle photo général, éviter l'effet plastique.
4. Réassemblage ffmpeg : scale/crop exact 720x1280, fps d'origine
   conservé (ne pas inventer de fluidité ; interpolation seulement si
   saccade mesurée et assumée), H.264, CRF 18-20, yuv420p.
5. Alternative rapide si Real-ESRGAN trop lent sur CPU partagé :
   ffmpeg scale lanczos + unsharp léger + denoise doux, comparer
   une frame des deux voies avant de traiter tout le lot.
6. Audio : si piste générée présente, l'écouter ; sinon voix off,
   musique et sons d'action ajoutés au montage, loudness mesuré.
## Commandes de référence (adapter chemins)
- Mesurer : ffprobe -v error -show_streams -show_format clip.mp4
- Frames : ffmpeg -i clip.mp4 frames/%04d.png
- Dernière frame : ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 fin.png
- Conformage : ffmpeg -framerate <fps> -i up/%04d.png
  -vf "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280"
  -c:v libx264 -crf 19 -pix_fmt yuv420p clip-720p.mp4
## QC obligatoire
- Comparer frame source 480p et frame upscalée à 100 % : visage,
  mains, produit, contours, artefacts d'upscale (halos, plastique).
- Coins inspectés : aucun filigrane avant ni après traitement.
- Texte/prix/logo : jamais dans le clip, motion design net par-dessus
  en 720p, contenu dans ses panneaux, aucun débordement.
- Poids fichier et durée mesurés ; sous-titres et voix synchronisés
  sur l'action, voix entière non découpée.
## Quand refuser Flyne pour un plan
- Gros plan visage parlant, produit avec étiquette à lire, foule,
  détail fin vendu comme argument : préférer natif 720p Flow/Vids.
- Flyne excelle en volume : variantes, plans d'ambiance, transitions
  première/dernière frame, secours sans quota.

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
