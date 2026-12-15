# Lip-sync sans GPU : ce qui est possible sur CPU (et ce qui ne l'est pas)

## Use when / Not for
- **Use when** : machine sans GPU (VM, petit portable) et décision à prendre sans perdre temps ni argent.
- **Not for** : lancer un modèle de diffusion sur CPU en espérant un rendu de pub, contourner une licence non commerciale.

## Vérité technique
- LatentSync, Hallo2/3, EchoMimicV2/V3, InfiniteTalk, MultiTalk, HunyuanVideo-Avatar, Sonic, FantasyTalking, OmniAvatar : README exigeant **NVIDIA CUDA** ; low-VRAM réduit la VRAM, ne supprime pas le GPU.
- MuseTalk : CUDA aussi ; plancher documenté GPU laptop 4 Go fp16 (~5 min pour 8 s), pas un CPU.
- Wav2Lip : seul historiquement testable sur CPU pour de très courts extraits, mais bouche 96x96 floue et **licence non commerciale/recherche** : inutilisable pour des pubs vendues, même en dépannage.
- Toute promesse de diffusion gratuite sur CPU en quelques minutes est non prouvée tant qu'un test chronométré sur la machine réelle ne l'a pas montrée.

## Ce qui se fait très bien sur CPU (préparation)
1. Nettoyer la voix : débruitage léger, normalisation, retirer musique/effets sous la parole pilote, garder la voix entière.
2. Préparer la vidéo : 25 fps, cadrage 720p, stabilisation légère, bouche dégagée, extrait test 5-8 s avec silence + bilabiales.
3. Préparer prompts/textes, sous-titres, habillage motion design, montage avant/après.
4. Fiche de rendu : modèle, version, paramètres, VRAM requise, licence vérifiée, durée, budget GPU estimé.
5. Valider cadrage et texte avec un montage voix posée avant de louer du GPU.

## Voies de sortie réalistes
- GPU loué à l'heure ou Colab gratuit quand un GPU est effectivement alloué : extrait test d'abord, long rendu dans la même session.
- Petit GPU local 4-8 Go : MuseTalk 1.5 (4 Go fp16) ou LatentSync 1.5 (8 Go).
- Outil hébergé : seulement **sans filigrane** dans l'offre utilisée et validé sur extrait ; filigrane gratuit = refus selon les règles utilisateur.
- Ne jamais payer/engager un compte sans accord explicite nommant outil et montant.

## Critères de décision mesurables
- Ratio temps CPU / durée vidéo supérieur à ~30x le temps réel sur un test : arrêter, basculer GPU.
- Coût GPU de l'extrait test d'abord ; extrapoler au clip complet avant engagement.
- Licence commercial ou non tranchée avant le rendu, pas après.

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

## Classement sur la machine réelle (résumé)
- Machine : 4 cœurs partagés, ~2,1 Go RAM disponibles, aucun GPU, Python 3.12.
- N°1 recommandé : DH_live_mini (39 Mflops/frame, visage 128, CPU officiel depuis 2025-03-11, MIT, sans entraînement) — détail, limites Linux et commandes exactes dans la skill choisir-modele-lip-sync.
- MuseTalk et LatentSync : GPU-only par leur doc (4 Go VRAM fp16 minimum testé ; 8/18 Go VRAM publiés), à ne pas tenter sur CPU.
- Wav2Lip+GFPGAN : plus net mais Wav2Lip non commercial et RAM tendue ; Ultralight : entraînement GPU par personne et pas de LICENSE ; Duix : 32 Go RAM + RTX 4070.
