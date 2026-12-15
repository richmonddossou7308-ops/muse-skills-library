---
name: musetalk-realtime-presenter
description: >-
  Use when building a near-real-time French presenter by repainting only the mouth-jaw region of an existing consented presenter video or still with MuseTalk 1.5 audio. Not for generating a whole new body, face swap, or dubbing a third party without consent.
version: 1.0.0
---

# MuseTalk présentateur temps réel

MuseTalk (Tencent Music Lyra Lab) fait de l'inpainting latent en une étape sur une zone visage 256x256, guidé par Whisper. Angle présentateur : on garde un plan présentateur validé (cadrage, fond, gestuelle) et on remplace seulement la bouche pour chaque nouveau script, ce qui donne une série cohérente en 720p sans régénérer la scène.

## Quand l'utiliser / ne pas l'utiliser
Use when building a near-real-time French presenter by repainting only the mouth-jaw region of an existing consented presenter video or still with MuseTalk 1.5 audio. Not for generating a whole new body, face swap, or dubbing a third party without consent.

## Prérequis réels
- GPU NVIDIA : 4 Go VRAM testés en fp16 (RTX 3050 Ti laptop, ~5 min pour 8 s) ; temps réel 30 fps+ revendiqué sur Tesla V100 seulement, ne pas le promettre sur petit GPU
- Licence MIT du code et du modèle, usage commercial permis selon le README ; vérifier les dépendances listées dans le fichier LICENSE
- Vidéo source 25 fps recommandée (fréquence d'entraînement), visage frontal net, bouche visible, sans main ni micro devant la bouche
- Audio propre voix seule, sans musique sous la voix pendant l'inférence ; ajouter la musique au montage après
- Consentement écrit de la personne filmée pour réutiliser son image avec de nouveaux propos

## Méthode
1. Filmer ou choisir un plan présentateur de référence de 10-30 s, regard caméra, lumière douce, fond simple, en 720x1280 ou 1280x720
2. Préparer l'avatar une fois (mode temps réel du dépôt : cache des coordonnées, latents et masques par avatar_id) pour ne pas recalculer la détection à chaque phrase
3. Découper le script en phrases courtes, générer la voix française, vérifier la prononciation avant tout rendu image
4. Lancer l'inférence phrase par phrase, puis assembler les segments avec des coupes sur les silences naturels
5. Contrôler bouche fermée sur les silences et les consonnes bilabiales (p, b, m) en français
6. Exporter en 720p sans filigrane, ajouter sous-titres et divulgation IA, garder le fichier maître et le script versionnés

## Paramètres et réglages qui comptent
- --version v15 avec --extra_margin 10 et --parsing_mode jaw (défauts v1.5) ; --bbox_shift seulement en v1.0 pour ouvrir/fermer la bouche
- batch_size du script temps réel plus grand que le script hors ligne : monter seulement si la VRAM suit, sinon OOM
- Zone visage 256x256 : si le visage occupe une grande partie du cadre 720p, prévoir restauration faciale externe ou plan plus large
- 25 fps de bout en bout pour éviter les saccades de conversion

## Pièges fréquents
- Croire le temps réel sur 4 Go : le chiffre 30 fps+ est un chiffre V100, le bas de gamme est très lent
- Bouche qui bouge pendant les silences : tester un segment muet avant la série complète
- Visage trop grand dans le cadre : la zone 256x256 devient floue en 720p
- Audio avec écho ou musique : Whisper guide mal, la synchro se dégrade

## Critères qualité avant livraison
- Synchro perçue < 1 image de décalage sur les plosives, bouche fermée au repos
- Aucun tremblement de mâchoire ni dent dédoublée en lecture à vitesse normale
- Identité, fond et vêtements strictement inchangés d'un épisode à l'autre

## Limites honnêtes
Ne crée ni gestuelle ni expressions nouvelles : si le plan de base est figé, le présentateur reste figé hors bouche. Pour un corps qui bouge, voir EchoMimic ou Hallo ; pour une conversation, voir conversational-avatar-agent-design.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- https://github.com/TMElyralab/MuseTalk (README et LICENSE, vérifiés par recherche publique déc. 2026)
- Revérifier licence, prix et règles de plateforme à la source officielle avant un usage commercial, car ils évoluent.

## Checklist de livraison
- [ ] Script approuvé et versionné, faits et prix revérifiés sur la source
- [ ] Consentement image et voix en vigueur pour ce canal et ce propos
- [ ] Test court validé avant production complète, défauts bloquants absents
- [ ] Export 720p sans filigrane, son nivelé, sous-titres relus en mobile
- [ ] Divulgation IA activée sur chaque plateforme de diffusion
- [ ] Archive complète : script, voix, réglages, version, date, relecteur
- [ ] Procédure de correction ou retrait connue de la personne qui publie

## Décisions à trancher avant de produire
- Format principal : 9:16 social, 16:9 formation, ou déclinaison des deux dès le cadrage
- Personnage : personnel consenti, stock licencié, ou fictif assumé comme tel
- Niveau de réalisme visé et divulgation correspondante, sans zone grise
- Budget réel : GPU local, cloud, crédits hébergés, ou réponses pré-rendues
- Qui valide le contenu métier, qui valide la conformité, qui publie
- Durée de vie prévue de la vidéo et facilité de correction d'un segment

## Exemple d'application
- Cas type : série courte pour une boutique ou un centre de formation au Bénin, public mobile francophone.
- Commencer par un épisode test complet plutôt qu'une série entière non validée.
- Mesurer le retour réel du public visé, puis ajuster accroche, rythme et cadrage.
- Garder personnage, voix et scène constants pour construire la reconnaissance.
- Documenter ce qui a marché dans la fiche de série pour l'épisode suivant.
