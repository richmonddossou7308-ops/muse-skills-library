# FreeImageToVideo — du 480p 4 s au livrable 720x1280 (13 déc. 2026)
## Point de départ prouvé
- Lane gratuite freeimagetovideo.ai : MiniMax H3, 480p, 4 secondes, son natif,
  sans filigrane, usage personnel seulement (voir skill lane gratuite).
- Ce n'est ni du 720p natif, ni du 5 s natif : les deux écarts doivent être
  dits à l'utilisateur avant tout montage présenté comme conforme.
- Le payant (dès 14,90 $/mois) monte à 768p/15 s et débloque le commercial ;
  sans accord de paiement explicite, on reste en gratuit personnel.
## Préparation de l'image source
- Partir d'une image 9:16 nette, sujet centré, marges de sécurité haut/bas
  pour sous-titres et motion design ajoutés ensuite au montage local.
- Éviter texte fin, logos et prix dans l'image : le modèle les déformera ;
  prix/contacts se posent en motion design net par-dessus, jamais générés.
- Personne réelle : consentement écrit avant upload ; produit client sensible :
  s'abstenir (éditeur individuel, juridiction non publiée, traitement US).
## Prompt pour 4 secondes utiles
- Une seule action lisible en 4 s, début et fin stables pour enchaîner.
- Décrire le son voulu dans le prompt : ambiance, effet, réplique très courte.
- Caméra simple (fixe, lent push-in) : les mouvements complexes en 480p
  amplifient les artefacts une fois upscalés.
- Prévoir le raccord : dernière frame propre réutilisable comme image du
  clip suivant si une continuité est nécessaire.
## Upscale et QC
1. ffprobe du MP4 téléchargé : résolution réelle, fps, durée, piste audio,
   poids. Noter les valeurs, ne pas recopier la fiche marketing.
2. Extraire frames début/milieu/fin ; vérifier visage, mains, texte, coins.
3. Upscale local (Real-ESRGAN ou ffmpeg lanczos + netteté douce) vers
   720x1280 exactement ; comparer avant/après à 100 % sur téléphone.
4. Si artefacts visibles après upscale : rejeter et régénérer (lane sans
   plafond quotidien) plutôt que livrer du flou maquillé.
5. Audio : écouter la piste native ; si voix parasite ou son incohérent,
   couper et poser voix off/musique au montage, le dire dans le journal.
6. Durée : monter en 4 s assumés, ou gel/ralenti léger documenté ; ne pas
   annoncer « clip 5 s » si la source fait 4 s.
7. Motion design, sous-titres, prix et contacts ajoutés localement par-dessus.
8. Export final 720x1280, loudness nivelée, contrôle muet + sonore.
## Licence — le point bloquant
- Gratuit = personnel. Pub client, boutique, chaîne monétisée : interdit par
  les conditions lues, même sans filigrane. Le sans-filigrane ne vaut pas
  licence commerciale ; ne jamais confondre les deux devant l'utilisateur.
- Pour du commercial gratuit, revenir à la chaîne : Flow, Vids, LoreMotion,
  Flyne/Upsampler/HF Wan, Movoa, CogVideoX en ligne, motion design local,
  en vérifiant la licence de chaque route au cas par cas.
## Place dans la chaîne
Outil de test personnel et de brouillon sonore rapide ; pas une route de
livraison client en gratuit. Son intérêt propre : son natif sans plafond
quotidien, là où Flyne gratuit ne promet pas d'audio.

## Règles non négociables (utilisateur)
- Sortie livrée 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips courts enchaînés (cible 5 s), pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté, on passe au suivant.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Voix off gardée entière, jamais découpée mot à mot pour forcer la synchro.
- Aucun paiement, compte ou clé sans accord explicite ; quotas annoncés honnêtement.
- Aucun contournement : pas de bot, pas de rotation d'IP, pas de multi-comptes,
  pas de scraping ni d'automatisation interdite par les CGU du service.
- Aucun upload client sensible sur un service douteux ou à privacy ambiguë.
## Critères d'acceptation
- Frames début/milieu/fin extraites et inspectées (visage, mains, texte, 4 coins).
- Durée, résolution, fps, piste audio, poids mesurés par ffprobe avant annonce.
- Limite réelle dite : résolution native, durée native, licence applicable.
- Journal : date, service, modèle affiché, prompt, file/coût observé, verdict.
