---
name: montage-qa-frames-controle-final
description: Contrôle final d'un montage court avant envoi : extraction de frames horodatées en planche contact, mesures ffprobe et loudnorm, grille de défauts (texte débordant, visage faux, filigrane, bouche, safe zones, prix) et verdict livrable ou à corriger. Activer avant toute livraison vidéo à l'utilisateur ou publication. Ne pas activer pour l'audit d'un site ou d'un document.
---

# QA frames : contrôle final d'un montage

## Quand activer / ne pas activer
- Activer : avant d'envoyer une vidéo finie, avant publication, après toute reprise de montage.
- Ne pas activer : contrôle d'un site, d'un PDF ou d'une image unique.
- Voisine : `edit-delivery-qa` (audit général) ; ici grille resserrée sur les défauts déjà vus chez l'utilisateur et verdict binaire avant envoi.

## Mesures automatiques d'abord
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration,size -of default=noprint_wrappers=1 final.mp4
ffmpeg -i final.mp4 -af loudnorm=print_format=json -f null -   # intégré, pic vrai
ffmpeg -i final.mp4 -vf "blackdetect=d=0.2:pix_th=0.10" -f null - 2>&1 | grep blackdetect
ffmpeg -i final.mp4 -af silencedetect=noise=-45dB:d=0.8 -f null - 2>&1 | grep silence_start
```
Seuils maison : 720×1280 (ou format convenu), durée dans la cible ±0,5 s, intégré ≈ -14 LUFS ±1 pour les pubs/épisodes publiés, pic ≤ -1 dBTP, aucun noir ni silence non voulu > 0,8 s, taille compatible WhatsApp si envoi WhatsApp (< 16 Mio visé).

## Planche contact de frames
```bash
ffmpeg -i final.mp4 -vf "fps=1,scale=180:320,tile=6x6:margin=4:padding=4" -frames:v 1 planche.png
# Frames ciblées : 0,5 s, chaque coupe +0,3 s, finale -1 s
ffmpeg -ss 0.5 -i final.mp4 -frames:v 1 frame-debut.png
```
Lire la planche en entier, puis zoomer sur toute frame douteuse en pleine résolution.

## Grille de défauts à cocher un par un
1. Texte : rien ne déborde de son carton, rien n'est couvert par une image, orthographe des noms/prix/dates conforme à la source.
2. Visages : ressemblance, pas de barbe ajoutée à un personnage glabre, bouche non floutée, mains plausibles.
3. Fond : pas de flash de fond bleu/vert au démarrage, pas de bord de détourage visible.
4. Filigrane : aucun, y compris petite étoile d'outil en coin — recadrer ou régénérer, et le signaler.
5. Safe zones : prix/CTA/visage hors zones d'interface TikTok/IG.
6. Synchro : voix et actions alignées ; produit nommé = produit visible au même moment.
7. Finale : tenue ≥ 3 s, contact/CTA lisibles, pas de carton vide qui attend.
8. Audio : aucun whoosh excessif, un son discret par action réelle, voix jamais bégayante.

## Verdict
- LIVRABLE : mesures + grille au vert, réserves éventuelles écrites en une ligne chacune.
- À CORRIGER : liste numérotée des défauts avec timecodes ; ne jamais écrire « vérifié » sans avoir regardé la planche.
- Présenter le fichier avec ses mesures (durée, résolution, taille, LUFS) et un lien direct téléchargeable, l'aperçu de chat pouvant ne pas s'afficher.

## Application [chaîne] / TikTok
- Chaque partie d'épisode et chaque pub passent cette grille avant envoi ; TikTok : même grille + légende et réglages présentés, publication seulement après feu vert explicite pour la première vidéo.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Ordre de contrôle qui fait gagner du temps
1. Mesures automatiques (30 s) : si la résolution, la durée ou le niveau sont faux, corriger avant de regarder les images.
2. Planche contact 1 image/s : repérer les défauts évidents en un coup d'œil.
3. Frames pleines résolution aux endroits douteux : début, chaque carton, chaque prix, finale.
4. Écoute complète au casque, puis 10 s sur haut-parleur de téléphone.
5. Verdict écrit avec timecodes ; aucune correction « de mémoire » sans re-contrôle de la frame corrigée.
## Défauts déjà vus à chercher en priorité
- Fond bleu visible au démarrage d'un clip détouré ; écrit qui déborde de son carton ; panneau qui cache les éléments qu'il devait présenter.
- Bouche floutée ou désynchronisée ; personnage qui ne ressemble plus à la photo de référence ; barbe apparue sur un visage glabre.
- Pastille ou carton vide qui attend quelques secondes en finale ; prix affiché différent du prix validé.
- Étoile ou filigrane d'outil en coin inférieur ; photo retournée avec texte en miroir.

## Rapport QA minimal à joindre à la livraison
- Mesures : durée, résolution, fps, taille du fichier, LUFS intégrés, pic vrai.
- Grille des 8 défauts : conforme ou défaut avec timecode, un par ligne.
- Réserves honnêtes : plan en Ken Burns, synchro au segment, étoile d'outil recadrée.
- Verdict : livrable ou à corriger, daté, avec le nom du fichier contrôlé.
- Ce rapport accompagne le lien direct ; il remplace tout « vérifié » sans preuve.
## Après correction
- Re-contrôler uniquement les frames et mesures touchées, plus une écoute complète si l'audio a changé.
- Mettre à jour le verdict ; ne jamais laisser deux verdicts contradictoires dans le dossier.
