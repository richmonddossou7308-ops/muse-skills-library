# Perchance vidéo — vigilance (vérifié 13 déc. 2026)
## Fait central
- Il n'existe AUCUN générateur vidéo officiel Perchance et aucun plugin
  vidéo officiel : les plugins IA de perchance.org font images
  (text-to-image-plugin) et texte (ai-text-plugin) seulement.
- Toute page « vidéo » sur perchance.org est créée par un utilisateur
  communautaire, modifiable à tout moment, code lisible via Edit.
  La privacy officielle le dit : traiter chaque page comme une page
  aléatoire d'internet, ne jamais y saisir de données privées/sensibles.
- perchance.org/ai-video-generator = « coming soon » depuis 2024 ;
  perchance.org/video-generator = page blague. Homonyme SEO
  perchanceaigenerator.com ≠ Perchance officiel : écarter.
## Les 4 familles réelles (code lu par tiers oct.-nov. 2026)
1. Images cousues : stills IA enchaînés, pan/zoom/crossfade — slideshow,
   pas de vrai mouvement (pretty-ai-video-generator,
   text-to-video-ai-generator). Voir skill dédiée.
2. Modèle réel embarqué : iframe Hugging Face LTX-Video / Wan 2.2 —
   vrai mouvement mais quota GPU quotidien (ltx-video,
   image-to-video-test). Voir skill dédiée.
3. Faux générateurs : fausse progression puis une image fixe.
4. Éditeurs/animateurs navigateur : Ken Burns, parallax, timeline.
## Affirmation utilisateur : verdict
« Sans inscription, sans crédit, sans plafond, sans filigrane » =
FAUX pour la vraie vidéo (quota Hugging Face quotidien), partiellement
vrai seulement pour les slideshows d'images cousues (≤768 px, pas de
vrai mouvement, pas 720x1280). Aucune place livrable dans la chaîne.
## Droits et privacy
- Terms Perchance : images/texte IA utilisables commercialement.
  Cela ne couvre ni les pages communautaires ni les modèles tiers
  embarqués (Wan 2.2 Apache 2.0 ; LTX licence Lightricks propre).
- Uploads : selon la page, image envoyée au service image Perchance,
  à un Space Hugging Face, ou trackers ajoutés par l'auteur (ex.
  Google Analytics). Galeries publiques si sauvegarde. Aucun upload
  client sensible, aucun visage sans consentement.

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
## Comment inspecter une page Perchance avant usage
- Bouton Edit : lire le code, chercher les imports de plugins.
- Import text-to-image-plugin seul = images cousues, pas vraie vidéo.
- Iframe hf.space = modèle Hugging Face, quota quotidien applicable.
- Scripts tiers (analytics, pubs, embeds) = données partant ailleurs.
- Date de dernière édition et auteur : une page abandonnée casse souvent.
- Promesses 4K/lip-sync/physique sans modèle = faux générateur probable.
## Réflexes
- Ne jamais payer, se connecter ou donner un e-mail sur une page
  communautaire qui se prétend « Perchance officiel vidéo ».
- Signaler dans le journal le nom exact de la page utilisée, pas
  « Perchance » en général : chaque page est un opérateur différent.
