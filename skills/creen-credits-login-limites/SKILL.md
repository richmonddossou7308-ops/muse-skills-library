# Creen — limites réelles vs « free & unlimited » (13 déc. 2026)
## Ce que dit le marketing officiel
- « Free & Unlimited », « no sign up, no login », « massive free quota on
  select models », 1080p max, 10 s/clip, sans filigrane sur certains tiers.
- La restriction est dans la phrase : « on select models/tiers ». Les modèles
  premium « may require credits ». Aucun plafond chiffré publié sur les pages
  marketing lues ; le quota exact n'y est pas nommé.
## Ce que rapportent les tests indépendants (oct.–déc. 2026)
- Login en pratique : popup d'inscription Google/Apple à l'arrivée ; création
  rapportée comme exigeant un compte malgré le « no login » (scrutool, oct.).
- Gratuit = crédits quotidiens : 100 crédits/jour avec reset (firmcritics,
  scrutool, filmora) ; un autre test (bunnypick, nov.) rapporte 70 crédits de
  départ non renouvelés quotidiennement. Contradiction = quota instable.
- Coût vidéo rapporté : ~50 crédits un clip 5 s 480p sans son, 70 avec son
  (Creen AI 2.0) ; 10 s avec son = 140 crédits, refusé faute de solde.
  Donc en pratique 1 à 2 clips vidéo gratuits par jour, pas de l'illimité.
- Image maison ~1 crédit : le quota sert surtout aux images, pas à la vidéo.
- Stockage gratuit rapporté : médias conservés 7 jours puis effacés.
- Filigrane : un clip gratuit testé sans filigrane visible ; mais le pricing
  liste « no watermark » comme avantage des plans payants, donc non garanti
  sur toutes les routes gratuites. Vérifier les 4 coins à chaque export.
- Commercial : ambigu (voir skill modèles/vigilance) ; ne pas livrer client
  sur le gratuit tant que la licence n'est pas écrite noir sur blanc.
## Prix payants rapportés (à reconfirmer sur creen.ai/pricing)
- Plus 15 $/30 j (7,50 $/mois en annuel), 3 000 crédits/mois ; Pro 29 $
  (14,50 annuel), 8 000 ; Max 59 $ (29,50 annuel), 20 000 ; Ultra 189 $
  (94,50 annuel), 80 000. Crédits de plan non reportés d'un cycle à l'autre.
- Credit packs séparés auto-renouvelés : dès 10 $/mois pour ~3 000 crédits,
  jusqu'à 600 $/mois ; packs non expirants, consommés après les crédits de
  plan. Sources tierces divergentes sur les montants exacts des packs.
- Aucun paiement sans accord explicite ; ces prix servent à décider, pas à
  acheter. Attention aux abonnements de packs qui s'ajoutent au plan.
## Workflow si un test est autorisé
1. Accord explicite d'abord si un compte Google/Apple est exigé ; jamais de
   création d'office, jamais de multi-comptes pour refaire le quota.
2. Contenu de test non sensible uniquement : pas de client, pas de visage
   réel sans consentement, rien de confidentiel (privacy ambiguë, HK).
3. Relever avant génération : modèle exact, coût en crédits affiché,
   résolution/durée choisies (viser 720p, 5 s, 9:16 si proposés).
4. Générer UN clip, télécharger aussitôt (stockage 7 jours rapporté).
5. ffprobe + frames + 4 coins : résolution réelle vs annoncée, fps, audio,
   filigrane, durée. Journaliser coût et verdict par modèle testé.
6. Si login forcé, coût opaque, filigrane ou qualité insuffisante : arrêter,
   revenir à la chaîne habituelle, ne pas contourner.
## Verdict affirmation utilisateur
- « Générateur gratuit et illimité avec plus de 26 modèles » : FAUX pour
  l'illimité vidéo (quota de crédits quotidien rapporté, 1-2 clips/jour),
  NON PROUVÉ pour les 26+ modèles servis réellement, conditions précises
  instables et contradictoires entre marketing, pricing et tests.
## Place dans la chaîne gratuite
Hors chaîne de livraison ; vigilance et test personnel seulement. Flow, Vids,
LoreMotion, Flyne/Upsampler/HF Wan, Movoa, CogVideoX en ligne et motion
design local restent les routes de production.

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
