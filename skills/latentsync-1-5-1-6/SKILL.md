# LatentSync 1.5 / 1.6 (ByteDance)

## Use when / Not for
- **Use when** : vidéo de visage déjà tournée + nouvelle voix (doublage FR, correction de texte d'une présentatrice), priorité précision labiale et netteté de bouche.
- **Not for** : partir d'une photo fixe, animer le corps, streamer en direct, tourner sur CPU, promettre du commercial sans relire la licence des poids.

## Faits vérifiés (README officiel bytedance/LatentSync)
- Méthode : diffusion latente conditionnée par l'audio (base Stable Diffusion) avec supervision SyncNet ; pas de modèle 3D ni de landmarks intermédiaires.
- **1.5 (14 mars 2025)** : couche temporelle (cohérence), meilleur sur vidéos chinoises, inférence **8 Go VRAM min**, zone 256.
- **1.6 (11 juin 2025)** : entraîné **512x512** pour réduire le flou dents/lèvres, inférence **18 Go VRAM min**.
- Licence : dépôt **Apache-2.0** ; carte Hugging Face du modèle 1.6 en **OpenRAIL++** — traiter code et poids séparément avant commercial ou redistribution.
- Pipeline de données : vidéo rééchantillonnée 25 fps, audio 16 000 Hz ; aligner ses entrées sur ces valeurs.
- Interfaces documentées : Gradio (python gradio_app.py) et CLI (./inference.sh) après source setup_env.sh selon le README — n'exécuter que sur GPU adapté et avec accord explicite.

## Choisir 1.5 ou 1.6
- GPU 8-16 Go : 1.5, bouche plus douce ; compenser par cadrage moins serré (plan poitrine plutôt que très gros plan).
- GPU 18 Go+ (24 Go confortable) et gros plan : 1.6.
- Ne pas upscaler agressivement la bouche 256 de la 1.5 pour simuler la 1.6 : artefacts dents/gencives ; réduire la taille du visage dans le cadre final 720p.

## Étapes (guide, seulement sur GPU validé)
1. Vidéo source propre : visage net, bouche visible, pas d'occlusion durable, 25 fps, cadrage stable ; audio voix entière, propre, sans musique sous la parole si possible.
2. Tester 5-8 s représentatives avec les paramètres par défaut du script officiel.
3. Inspecter image par image : dents, langue, fermeture complète sur /p b m/, silence immobile, jonction bouche/peau.
4. Ajuster un seul paramètre à la fois (skill réglages), re-tester le même extrait, puis durée complète.
5. Remuxer avec la voix originale entière, exporter 720p, vérifier durée image = durée audio à la frame près.

## Pièges réels
- Guidance trop haute : synchro serrée mais distorsion/jitter (avertissement explicite du README).
- Profil marqué, main devant la bouche, micro casque : la régénération peut effacer/déformer l'objet.
- Langue : données surtout anglais/chinois ; tester en français les nasales et /u/ /y/ sur l'extrait.
- Dépôt sans nouvelle release depuis juin 2025 : épingler une version.

## Critères qualité mesurables
- Silence 1 s : aucun mouvement parasite. Fermetures bilabiales nettes ; pas de dents fondues en pause sur 3 frames au hasard.
- VRAM pic et temps/seconde notés ; si hors budget, descendre en 1.5 plutôt que découper l'audio.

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
