---
name: montage-rythme-respiration-coupes
description: Régler le rythme d'un montage court : courbes de densité de coupes par format, durées de plans cibles, silences volontaires à garder, détection des temps morts mesurés sur la timeline. Activer quand une vidéo semble lente, saccadée ou sans tension. Ne pas activer pour couper les silences d'une prise unique (montage-silences-faux-departs-meilleure-prise) ni pour synchroniser sur la musique seule (beat-sync-editing).
---

# Rythme de montage : densité de coupes et respirations

## Quand activer / ne pas activer
- Activer : retour « c'est lent / ça traîne / c'est saccadé », épisode à resserrer sans perdre l'émotion, pub à dynamiser.
- Ne pas activer : nettoyage d'une prise, synchronisation musicale pure, génération de clips.

## Repères de densité (plans par minute, départ à ajuster)
| Format | Plans/min | Durée de plan typique |
|---|---|---|
| Pub motion design | 20–35 | 1,7–3 s |
| Drame vertical | 10–18 | 3,5–6 s, réactions tenues plus longues |
| Face caméra | 15–25 (jump cuts) | 2,5–4 s |
| Produit en main | 15–22 | 2,7–4 s, prix tenu ≥ 2 s |
| Tutoriel écran | 8–14 | 4–7 s par étape |

## Méthode
1. Mesurer la timeline réelle : liste des coupes (journal de montage ou détection de scènes) :
   `ffmpeg -i clip.mp4 -filter:v "select='gt(scene,0.35)',showinfo" -f null - 2>&1 | grep showinfo`
2. Tracer la courbe : durée de chaque plan dans l'ordre ; repérer les plans > 1,8× la médiane (temps morts probables) et les rafales < 0,4 s (saccades probables).
3. Classer chaque plan long : respiration dramatique (regard, révélation, décision) = garder ; attente vide (rien ne change à l'écran ni au son) = raccourcir ou cutaway.
4. Resserrer par paliers : d'abord les têtes/queues de plans (0,2–0,5 s), puis les plans entiers seulement si l'information est doublée.
5. Vérifier la courbe de tension : montée (plans qui raccourcissent) avant la révélation, tenue après, finale stable ≥ 3 s.

## Respirations à protéger
- 0,6–1,2 s de silence tenu avant une phrase décisive ; 1,5–3 s de réaction après.
- Une respiration par séquence suffit ; deux respirations collées = temps mort.
- Ne jamais raccourcir une respiration pour gagner 0,3 s si elle porte l'émotion : couper ailleurs.

## Pièges
- Rythme uniforme : même durée de plan partout = hypnotique, pas dynamique.
- Couper sur chaque mot : la voix devient hachée ; couper sur les idées et les gestes.
- Confondre vitesse et clarté : un prix ou une date illisible à force de coupes ne vend rien.

## QA chiffrée à livrer avec le montage
Durée totale, nombre de plans, durée médiane de plan, plan le plus long et pourquoi il est tenu, nombre de respirations volontaires. Comparer à la grille du format et justifier tout écart.

## Application [chaîne] / TikTok
- Épisodes : viser 10–18 plans/min, révélation en fin de partie, réaction tenue avant le cliffhanger. TikTok face caméra : jump cuts sur respirations, jamais en pleine syllabe.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple de diagnostic chiffré
- Épisode de 68 s, 14 plans, médiane 4,2 s, deux plans de 9 s et 11 s sans changement à l'écran.
- Densité : 12,4 plans/min, dans la grille drame ; le problème n'est pas la densité mais les deux plans morts.
- Correction : plan de 9 s raccourci à 5,5 s (tête et queue), plan de 11 s coupé par un cutaway insert de 2 s à la seconde 6.
- Nouvelle durée 62,5 s, médiane 4,0 s, respirations volontaires : 2, toutes deux avant/après la révélation.
## Lecture de la courbe en trois zones
- Ouverture (0–5 s) : plans courts ou un plan choc tenu ; jamais un plan moyen mou.
- Milieu : alternance plan d'action / plan de réaction ; la médiane de référence s'applique ici.
- Fin (derniers 15 %) : resserrement avant la révélation, tenue après, finale stable.
- Si les trois zones ont la même médiane, le montage est plat même si chaque plan est beau.

## Mesurer avant de couper : procédure
- Exporter la liste des coupes depuis le journal de montage ou la détection de scènes ffmpeg.
- Calculer durée totale, nombre de plans, médiane, plan le plus long, plans sous 0,4 s.
- Marquer sur la courbe les respirations volontaires pour ne pas les confondre avec des temps morts.
- Décider les raccourcissements plan par plan, jamais un pourcentage global appliqué partout.
- Re-mesurer après correction et joindre les deux séries de chiffres au rapport.
## Signes que le rythme est réparé
- Aucun plan ne dépasse 1,8× la médiane sans justification écrite.
- La révélation est précédée d'un resserrement visible sur la courbe.
- En relecture, aucune envie de regarder ailleurs pendant les respirations tenues.
