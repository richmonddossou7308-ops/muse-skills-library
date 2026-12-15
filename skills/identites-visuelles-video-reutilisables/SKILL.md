---
name: identites-visuelles-video-reutilisables
description: Système original d'identités visuelles pour vidéos courtes : 10 palettes × 10 traitements typographiques = 100 combinaisons documentées en jetons (couleurs, typo, cartons, sous-titres, cover) réutilisables d'un épisode à l'autre. Activer pour fixer ou décliner l'identité d'une série ou d'une marque en vidéo. Ne pas activer pour un logo seul ni pour l'identité d'un site web.
---

# Identités visuelles vidéo réutilisables

## Quand activer / ne pas activer
- Activer : série qui doit être reconnaissable en 1 seconde dans un fil, marque qui publie souvent, déclinaison d'une identité existante vers un nouveau format.
- Ne pas activer : création de logo, charte print, design de site ; une vidéo unique sans suite peut prendre une combinaison prête sans construire tout le système.

## Principe : 100 combinaisons, pas 100 fichiers
Une identité = 1 palette (10) × 1 traitement typographique (10). On documente les jetons une fois, on génère les cartons/sous-titres/covers depuis les jetons (PIL, Remotion ou HyperFrames), on ne redessine jamais à la main.

## 10 palettes de départ (hex, fond / accent / texte)
1. Bordeaux-or crème : #5A1220 / #C9A227 / #FFF6E8 — pâtisserie, fête.
2. Noir-blanc-or : #0B0B0D / #D4AF37 / #FFFFFF — concours, prestige.
3. Rouge cœur blanc : #D92323 / #FFFFFF / #1A1A1A — santé, urgence douce.
4. Vert forêt sable : #173F2C / #E3C878 / #F7F2E4 — nature, agriculture.
5. Bleu nuit turquoise : #0E2233 / #2EC4B6 / #EFF9F7 — tech, mobilité.
6. Indigo tie-dye : #23265D / #7FB2E5 / #FFFFFF — tissus, artisanat.
7. Terracotta lin : #A44A2A / #E8DCC8 / #2B1A12 — cuisine, fait maison.
8. Violet scène rose : #2A1245 / #FF5C8A / #FFF0F5 — musique, concert.
9. Gris ardoise jaune : #2E3440 / #F2C14E / #FFFFFF — atelier, mécanique.
10. Blanc pur verre : #FFFFFF / #B9C6D6 / #14202E — glassmorphism blanc lourd, clarté.

## 10 traitements typographiques
1. Titre géant condensé, mot-clé en accent. 2. Pilule sombre, mot actif surligné en dégradé. 3. Carte blanche icône + libellé. 4. Bandeau bas translucide flouté. 5. Chiffre énorme + libellé court. 6. Tampon incliné -4° (promo, date). 7. Lettres espacées capitales, filet fin. 8. Bulle de dialogue arrondie. 9. Étiquette prix dentelée. 10. Signature manuscrite en finale seulement.

## Jetons à figer par identité (fichier JSON par série)
```json
{"palette":"bordeaux-or-creme","fond":"#5A1220","accent":"#C9A227","texte":"#FFF6E8",
 "typo_titre":"condensee-grasse","typo_texte":"sans-lisible","rayon_carton_px":28,
 "sous_titres":{"position_y_pct":72,"mot_actif":"accent","fond":"pilule-sombre"},
 "cover":{"texte_mots_max":5,"position":"bas-gauche"},"logo_position":"haut-gauche"}
```

## Règles d'usage
- Une série = une combinaison stable ; changer de palette = nouvelle saison, annoncée, pas un caprice par épisode.
- Contraste texte/fond ≥ 4,5:1 mesuré, jamais jugé à l'œil sur un écran lumineux.
- Texte contenu dans son carton : mesurer la largeur réelle (PIL `textbbox`) et réduire la taille avant de déborder ; aucun écrit couvert par une image.
- Safe zones verticales : rien d'essentiel dans les 160 px du haut ni les 440 px du bas en 720×1280 (interface TikTok/IG).
- Glassmorphism blanc quand demandé : voile blanc ≈ 95 %, bordure renforcée, texte sombre — pas de verre sombre par défaut.

## Génération des éléments
- Cartons et covers : PIL (venv-image) depuis les jetons, export PNG 720×1280.
- Sous-titres et cartons animés : Remotion ou HyperFrames+GSAP quand l'animation compte ; sinon ASS incrusté par ffmpeg (plus rapide en CPU).
- Vérifier chaque élément sur une frame réelle du montage, pas sur fond vide.

## QA
- Reconnaissable en vignette 90×160 ? Lisible en muet, en plein soleil, en 2 secondes ?
- Même combinaison sur cover, sous-titres, cartons et finale : oui/non, corriger sinon.

## Application [chaîne] / TikTok
- [chaîne] : une combinaison unique (ex. palette 2 ou 8 + traitement 2) pour toutes les parties ; [boulangerie] : palette 1 + traitements 3/9 ; concours d'éloquence : palette 2 + traitement 7. TikTok @[compte] reprend la combinaison de la série publiée, pas une nouvelle par vidéo.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemples de combinaisons nommées
- « Bordeaux pilule » : palette 1 + traitement 2 — pubs pâtisserie, prix en pilule sombre, mot actif doré.
- « Noir tampon » : palette 2 + traitement 6 — concours, dates en tampon incliné or sur noir.
- « Indigo étiquette » : palette 6 + traitement 9 — tissus, étiquettes prix sur fond indigo.
- « Blanc verre carte » : palette 10 + traitement 3 — présentations claires, cartes blanches icône + libellé, glassmorphism blanc lourd.
- Nommer la combinaison d'une série et la citer dans chaque journal de montage : on ne rediscute pas les couleurs à chaque épisode.
## Déclinaison sans rupture
- Nouveau format (16:9, 4:5) : mêmes jetons, positions recalculées, tailles proportionnées à la largeur.
- Saison 2 : changer un seul axe (palette ou traitement), garder l'autre pour rester reconnaissable.
- Invité ou produit spécial : accent temporaire autorisé sur un élément, jamais sur les sous-titres ni la cover.
- Toute exception est notée dans le journal avec sa raison ; une exception répétée trois fois devient la nouvelle règle, documentée.
