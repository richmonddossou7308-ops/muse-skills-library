# Perchance ltx-video / Wan embarqué — limites (13 déc. 2026)
## Ce que c'est réellement
- perchance.org/ltx-video (page communautaire, éditée 30 sept. 2026
  selon lecture tierce) = cadre autour de deux Spaces Hugging Face :
  LTX-Video 0.9.8 13B distilled (texte ou image, 0,3-8,5 s) et
  Wan 2.2 14B (image seulement, 0,5-5 s, 16 fps, plus grand côté ≤832 px).
  Silencieux, MP4. Ouvrir le Space directement donne le même résultat.
- image-to-video-test : autre cadre Wan 2.2 preview + trackers Google.
- Une autre page communautaire Wan rapportée (s5v0of7kd2) annoncerait
  720x1280 en 9:16 et 2/3,5/5/8 s : NON vérifiée ici, page modifiable,
  liens vidéo expirant vite ; vérifier le code avant tout usage.
## Quota : le plafond réel
- Hugging Face ZeroGPU : ~2 min GPU/jour déconnecté, ~5 min avec compte
  gratuit, reset 24 h après premier usage ; LTX compte double.
  Retours utilisateurs : ~2-4 clips/jour, parfois échec dès le 1er essai,
  échecs comptant dans le quota. File et réveil du Space possibles.
- Donc « sans plafond quotidien » = FAUX. Aucun contournement
  (multi-comptes, rotation) : interdit par nos règles.
## Qualité/format vs nos règles
- Wan embarqué ≤832 px de plus grand côté : pas du 720x1280 natif
  garanti ; LTX selon réglages. Audio absent : voix off au montage.
- Verdict : secours/test de vrai mouvement quand la chaîne principale
  est épuisée, jamais source principale livrable. Préférer HF Wan direct
  (skills wan22-hf-space-*) plutôt que le cadre Perchance opaque.
## Sécurité
Image uploadée part chez Hugging Face via un cadre communautaire :
aucun upload sensible, consentement pour tout visage, télécharger le
MP4 immédiatement, ffprobe + frames avant tout usage.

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
- Limite réelle dite honnêtement, jamais présentée comme mieux qu'elle n'est.
- Journal : date, service/page, modèle affiché, prompt, file observée, verdict par clip.
## Stratégie quota si on l'utilise en secours
- Préparer image et prompt avant d'ouvrir la page : chaque essai compte.
- Clip court d'abord, taille alignée sur l'image, pas d'upscale demandé.
- Un seul mouvement simple : les échecs consomment le quota du jour.
- Télécharger le MP4 immédiatement, vérifier durée et résolution.
- Si message « try again in 24 hours » : passer à l'outil suivant,
  ne pas créer de comptes pour contourner le quota Hugging Face.
## Comparaison honnête
- HF Wan direct via nos skills wan22-hf-space-* : même quota, mais
  opérateur et réglages plus lisibles que le cadre Perchance.
- VideoPlus Fast / Flyne : pas de quota GPU quotidien annoncé,
  préférables pour le volume d'itération.
