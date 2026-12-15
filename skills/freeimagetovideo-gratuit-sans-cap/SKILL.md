# FreeImageToVideo.ai — lane gratuite vérifiée 13 déc. 2026
## Identité prouvée
- Domaine officiel : https://freeimagetovideo.ai/ (page /video, /terms-of-service
  mis à jour 8 déc. 2026, /privacy-policy, /about, lus 13 déc. 2026).
- Éditeur : entrepreneur individuel (« sole proprietor »), juridiction non
  publiée sur les pages lues ; contact support@freeimagetovideo.ai.
  Indépendant de MiniMax, pas affilié ni approuvé par lui.
- Modèle réellement servi : MiniMax H3 uniquement, via API tierces routées
  vers MiniMax. Pas de Veo/Kling/Sora ici malgré les comparatifs SEO tiers.
- Homonymes : free.ai, flyne.ai, flaq.ai sont d'autres services ; tout domaine
  approchant non lié depuis freeimagetovideo.ai = suspect, ne rien y saisir.
## Offre gratuite réelle (officiel)
- 1 clip sans compte ni carte ; ensuite compte gratuit sans plafond quotidien
  (« one clip without an account, then as many as you like on a free account »,
  CGU). Aucun solde de crédits sur le compte gratuit.
- Sortie gratuite imposée : 480p (plus basse résolution offerte), 4 secondes,
  son natif dans chaque clip, aucun filigrane/logo à l'export.
- Texte→vidéo ou photo→vidéo (photo = première frame). Rendu annoncé
  42 à 126 s dans leurs tests ; file partagée, 1 job à la fois par visiteur.
- Licence : usage PERSONNEL seulement en gratuit. Commercial, client ou
  chaîne monétisée = plans payants dès Starter 14,90 $/mois (768p, jusqu'à
  15 s, jusqu'à 9 photos de référence ou start/end frames, hors file gratuite).
  Autres plans : Creator 31,90, Pro 69,90, Studio 139 $/mois (annuel -17 % env.).
- Privacy : prompts/uploads filtrés, modération du fournisseur, revue humaine
  si signalé ; pas d'entraînement ni de galerie publique selon CGU/privacy ;
  identifiant navigateur + adresse réseau comptés en lane invitée ; données
  traitées notamment aux États-Unis via Cloudflare/Stripe/PayPal.
- Interdits CGU : personnes réelles sans consentement, deepfakes, contourner
  filtres/limites/file, scraping, bots/automatisation du site (API = payant),
  partage/revente de compte. Âge 18+.
- fps, ratios exacts, taille/format d'upload max : non publiés sur pages lues ;
  à mesurer au premier clip réel (ffprobe), ne pas supposer.
## Verdict affirmation utilisateur
- VRAI, avec bornes : image→vidéo avec son, 1 vidéo sans compte, puis sans
  plafond quotidien avec compte gratuit — mais 480p, 4 s (pas 5 s), file
  partagée, usage personnel seulement. « Sans plafond » n'est pas illimité
  en résolution, durée, simultanéité ni droits commerciaux.
## Workflow
1. Décider d'abord : usage personnel/test uniquement ? Si client/commercial,
   ne pas utiliser la lane gratuite ; passer à la chaîne habituelle.
2. Photo 9:16 propre, consentement si personne réelle, aucun contenu client
   sensible (entrepreneur individuel, juridiction non publiée).
3. Prompt anglais : sujet, UNE action tenant en 4 s, caméra, son voulu
   (pluie, foule, réplique courte) car l'audio natif fait partie du clip.
4. Générer le clip invité ; ne créer un compte gratuit qu'avec accord
   explicite de l'utilisateur (jamais d'office).
5. Télécharger immédiatement ; ffprobe (durée ~4 s, résolution, fps, audio).
6. Inspecter frames + 4 coins : filigrane absent attendu, visage, mains, texte.
7. Upscale local vers 720x1280 si qualité suffisante (skill dédiée), monter
   en clips de ~4 s assumés ou rallonger au montage sans inventer du 5 s natif.
8. Étiqueter IA là où plateforme/loi l'exige ; ne jamais présenter en réel.
## Place dans la chaîne gratuite
Hors chaîne commerciale/client (licence personnelle). Utile en test, brouillon
sonore et itération personnelle quand Flow/Vids/LoreMotion/Flyne sont épuisés ;
Flyne reste préférable en volume (5 s) mais sans son promis, ici le son natif
est l'atout. Ne remplace ni Flow/Vids (720p natif) ni LoreMotion.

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
