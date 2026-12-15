# MuseTalk 1.5 (Tencent Music Lyra Lab)

## Use when / Not for
- **Use when** : redoubler/corriger une vidéo de visage avec un petit GPU, itérer vite, licence commerciale claire.
- **Not for** : très gros plan où chaque dent compte (256 px), animation du corps depuis une photo, direct sans GPU.

## Faits vérifiés (README officiel TMElyralab/MuseTalk)
- Méthode : inpainting latent **en un seul pas** dans l'espace du VAE sd-vae-ft-mse, traits audio Whisper ; pas d'échantillonnage diffusion multi-pas, d'où la vitesse.
- Zone modifiée **256x256** bouche/mâchoire ; reste de l'image préservé.
- **V1.5 (mars 2025)** : pertes perceptuelle + GAN + synchronisation, entraînement deux étapes ; meilleure clarté, cohérence d'identité et alignement que V1.0 selon les auteurs.
- Vitesse : **30 fps+ sur Tesla V100** ; mais **RTX 3050 Ti laptop 4 Go fp16 : ~5 minutes pour 8 secondes**. Les deux chiffres sont vrais sur des GPU très différents — ne jamais citer le premier sans le second.
- Licence : **code MIT**, auteurs indiquant modèle utilisable pour tout usage y compris commercial ; dépendances documentées (sd-vae-ft-mse, Whisper, face-parsing MIT ; DWpose Apache-2.0) — relire le manifeste le jour de l'usage.
- Source recommandée : vidéo **25 fps**. Commande documentée type : sh inference.sh v1.5 normal (ou Gradio), seulement sur GPU validé et avec accord.

## Étapes (guide)
1. Source : visage frontal/3-4 net, bouche dégagée, 25 fps, lumière stable ; voix entière propre.
2. Test 5-8 s en v1.5, défauts (extra_margin 10, parsing_mode jaw).
3. Contrôler fermeture bilabiale, silence, couture mâchoire/cou, dents, barbe/moustache, lunettes.
4. Régler masque/marge si couture visible (skill réglages), sinon durée complète par segments courts vérifiés.
5. Export 720p, remux voix originale entière, contrôle synchro début/milieu/fin.

## Pièges réels
- 256 px : en 720p vertical visage plein cadre, bouche plus douce que le reste ; cadrer plan poitrine.
- Articulation parfois sous-jouée : bouche jolie mais paresseuse ; test bilabial + silence tranche.
- Tête rapide : traînée possible à la mâchoire lors de la fusion.
- fp16 petit GPU : plus lent, très légèrement moins propre ; prix des 4 Go.

## Critères mesurables
- Temps de rendu par seconde vidéo sur le GPU réel (pas le chiffre V100).
- Silence immobile, /p b m/ fermés, aucune couture visible à 100 % en 720p.
- Gros plan indispensable et GPU 18 Go+ : comparer LatentSync 1.6 sur le même extrait.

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
