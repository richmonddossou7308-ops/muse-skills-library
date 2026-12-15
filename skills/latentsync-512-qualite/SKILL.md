# LatentSync 1.6 en 512 : quand la netteté vaut 18 Go de VRAM

## Use when / Not for
- **Use when** : présentatrice en gros plan, dents/lèvres flous en 256, clip héros court, GPU 18 Go+ disponible.
- **Not for** : série de clips longs sur petit GPU (MuseTalk/LatentSync 1.5), direct, commercial sans lire OpenRAIL++.

## Faits vérifiés
- 1.6 (11 juin 2025) entraîné sur vidéos **512x512** pour atténuer le flou des versions 256.
- Inférence **18 Go VRAM minimum** publiés (contre 8 Go en 1.5) ; entraînement 512 bien plus lourd (30-55 Go selon config) — ne pas confondre.
- Code Apache-2.0 ; carte Hugging Face 1.6 **OpenRAIL++** : lire les restrictions des poids avant commercial/redistribution.
- Paramètres documentés : inference_steps 20-50, guidance_scale 1.0-3.0 (exemple officiel 20 / 1.5).

## Préparation gros plan
1. Source réellement nette : un visage flou en entrée ne devient pas net parce que le modèle est en 512.
2. Cadrage : visage grand avec marge ; zone régénérée couvrant bouche + menton sans manger les bords.
3. Extrait test 5-8 s en 1.6 comparé au même en 1.5/MuseTalk : ne payer le surcoût que si l'écart dents/lèvres est visible en 720p sur téléphone.
4. Guidance prudente (1.5 de départ), pas de 0,3 maximum : en gros plan le jitter se voit davantage.
5. Steps 20 d'abord ; 30-40 seulement si le flou résiduel est un flou de diffusion, pas de source.

## Coûts et limites
- Diffusion en 512 nettement plus lente qu'en 256 ; chronométrer l'extrait, extrapoler avant le long rendu.
- 18 Go minimum publié ne veut pas dire confortable : viser 24 Go ou segmenter pour éviter l'OOM.
- Aucun gain en plan large : la bouche y occupe trop peu de pixels pour que 512 change quoi que ce soit.

## Critères d'acceptation
- Dents séparées et lisibles en pause, lèvres nettes sans halo, silence immobile, aucun jitter en gros plan.
- Gain invisible à taille de livraison : revenir à 1.5 et garder le budget GPU.

## Fiche de rendu à remplir avant tout lancement
- Projet / client / usage commercial ou non, tranché par écrit.
- Personne animée : consentement confirmé, source du visage et de la voix.
- Modèle et version exacte, dépôt officiel, date de lecture du README et de la licence.
- GPU réel disponible : modèle, VRAM, CUDA ; jamais le GPU d'un article.
- Extrait test : durée, contenu (silence, bilabiales, voyelles), cadrage 720p.
- Paramètres de départ : uniquement ceux documentés par les auteurs.
- Budget temps : rendu de l'extrait chronométré, extrapolation au clip complet.
- Critère d'arrêt : défaut qui fera changer de réglage, de cadrage ou de modèle.

## Sources à relire le jour de l'usage
- README officiel du dépôt du modèle et son fichier LICENSE.
- Carte des poids (Hugging Face ou ModelScope) : licence parfois différente du code.
- Licences des dépendances : modèle de base, détecteur de visage, encodeur audio.
- Notes de version : une nouvelle version peut changer VRAM, paramètres et licence.

## Erreurs à ne pas commettre
- Citer un score LSE-C/LSE-D hors de son dataset et de son protocole.
- Promettre un temps de rendu lu sur un autre GPU que celui disponible.
- Présenter un outil hébergé avec filigrane comme une solution gratuite.
- Découper la voix mot à mot pour forcer une synchro qui résiste.
- Livrer sans test du silence ni contrôle des fermetures bilabiales.
- Confondre licence du code, licence des poids et licence des dépendances.


## Règles utilisateur non négociables
- Sortie par défaut **720p maximum** (720x1280 vertical ou 1280x720 paysage), jamais HD/1080p sauf demande explicite contraire.
- **Aucun filigrane** : un outil gratuit avec filigrane n'est jamais présenté comme solution gratuite valable.
- **Voix originale entière, jamais découpée mot à mot** pour forcer la synchro : on synchronise l'image sur la voix, pas l'inverse ; découper fait bégayer.
- Consentement : n'animer le visage/la voix d'une personne réelle qu'avec son accord explicite ; refuser les usages trompeurs, diffamatoires ou impersonnels sans consentement. Signaler le contenu synthétique quand le contexte l'exige.
- Ne jamais inventer un chiffre : si le README officiel ne donne pas de VRAM/vitesse/score, écrire « non publié par les auteurs ».
- Aucune installation, aucun compte, aucun paiement, aucune clé API sans accord explicite nommant l'outil et le coût ; cette skill est un guide, pas une autorisation d'exécuter.
