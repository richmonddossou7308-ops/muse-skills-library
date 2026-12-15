---
name: davinci-resolve-gratuit-linux-720p
description: "DaVinci Resolve édition gratuite sur Linux et PC adapté : installation officielle Blackmagic (formulaire d'enregistrement, installeur .run dans un zip), exigences GPU/RAM, limites honnêtes du gratuit (UHD/60 i/s, un GPU, pas de H.264/H.265 ni AAC sous Linux gratuit), montage, étalonnage de base, synchro voix Fairlight et export 720p sans filigrane via DNxHR + ffmpeg. Use when l'utilisateur veut installer ou utiliser Resolve gratuit, monter/étalonner/exporter en 720p, ou savoir si son PC suffit. Not for le pilotage Python Studio (davinci-resolve), ni le motion design Fusion détaillé (davinci-fusion-motion-design), ni une installation sur la machine Muse sans GPU, ni un miroir non officiel."
---

# DaVinci Resolve gratuit — Linux, PC adapté, export 720p sans filigrane

## Verdict machine Muse (prouvé, déc. 2026) : ne pas installer ici

Machine Muse mesurée : Ubuntu 24.04.5 LTS x86_64, 4 cœurs partagés,
7,8 Go de RAM (souvent ~0,6–3 Go disponibles), **aucun GPU** (pas de
`/dev/dri`, pas d'affichage), ~116 Go de disque libre.

Exigences officielles Linux, readme Blackmagic DaVinci Resolve 21.2.1
(mis à jour le 30 novembre 2026) :

- **Rocky Linux 8.6** (seule distribution Linux officiellement supportée ;
  Ubuntu n'est pas sur la liste, même si la communauté le fait tourner
  avec des correctifs non officiels) ;
- **32 Go de mémoire système** (ici : 7,8 Go au total, soit 4× moins) ;
- **GPU discret avec au moins 4 Go de VRAM**, OpenCL 1.2 ou CUDA 12.8,
  pilote AMD officiel ou NVIDIA Studio 580.119.02 ou plus récent
  (ici : aucun GPU, donc aucun OpenCL/CUDA matériel) ;
- outils IA avancés : 16 Go de VRAM ; rendu en arrière-plan :
  32 Go de RAM + 12 Go de VRAM.

Conclusion : le disque suffirait, tout le reste bloque (RAM, GPU, OS,
affichage). Resolve est une application graphique lourde pilotée par GPU,
pas un outil headless : même installé de force, il ne rendrait rien
d'utilisable ici. Sur Muse, garder les voies testées : Natron 2.5.0
(nodal headless), Blender 4.5.17 Cycles CPU, Remotion, HyperFrames,
ffmpeg. Resolve se prépare ici (plans, arbres de nœuds, réglages) et
s'exécute sur le PC adapté ci-dessous.

## Téléchargement officiel : enregistrement requis, pas de lien direct

- Source unique légale : le site de Blackmagic Design, page produit
  DaVinci Resolve, bouton de téléchargement gratuit, choix « Linux ».
- Le téléchargement gratuit passe par un **formulaire d'enregistrement**
  (« Register & Download ») demandant nom, e-mail, téléphone et adresse.
  Il n'y a pas de lien direct officiel sans ce formulaire, et les
  empaqueteurs tiers (AUR, NixOS…) exigent eux aussi que l'utilisateur
  télécharge lui-même l'archive à cause des conditions de licence.
- Règles : ne jamais créer de compte ni remplir le formulaire à la place
  de l'utilisateur, ne jamais utiliser de miroir non officiel, ne jamais
  contourner le formulaire. L'utilisateur télécharge lui-même, puis
  fournit le fichier ou l'installe sur son PC.
- Format livré : une archive **.zip** contenant l'installeur Linux
  **.run** (auto-extractible, assistant graphique, demande les droits
  administrateur, s'installe dans les dossiers système, option de
  désinstallation dans l'installeur) et les instructions PDF.
  Blackmagic ne publie pas la taille exacte dans son readme ; les
  sources tierces récentes indiquent environ **2,5 à 3 Go** de
  téléchargement pour la génération 21 — annoncer une fourchette,
  jamais un chiffre exact inventé. Prévoir nettement plus de disque
  libre pour l'installation, le cache et les médias.
- Dépendances Linux : pilote GPU officiel à jour (voir ci-dessus),
  bibliothèques système de Rocky Linux 8.6 ; sous Ubuntu/Debian, la
  communauté convertit le .run en paquet .deb avec des scripts tiers
  (non officiels, à la charge de l'utilisateur, sans support Blackmagic).

## Gratuit contre Studio (21.2.1, sources officielles)

| Point | Gratuit | Studio |
|---|---|---|
| Prix | 0, sans limite de temps, usage commercial permis | Licence unique payante (prix US affiché 295 $ en 2026, promos possibles ; vérifier le prix du jour) |
| Pages | Cut, Edit, Fusion, Color, Fairlight, Deliver, Photo | Idem + fonctions avancées |
| Sortie max | Ultra HD 3840×2160, 60 i/s | Jusqu'à 32K, 120 i/s |
| Filigrane | Aucun, sauf si un effet Studio est utilisé | Jamais |
| GPU | 1 GPU de traitement (Windows/Linux) | Multi-GPU |
| IA / effets | Base Resolve FX, étalonnage complet | Neural Engine (Magic Mask, isolation voix, sous-titres auto…), réduction de bruit, motion blur, FX supplémentaires |
| Fusion avancé | Nodal complet, planar tracker, Delta Keyer | + camera tracker, Cryptomatte… |
| Scripting Python externe | Non (déplacé en Studio en 21.1) | Oui |
| H.264/H.265 sous Linux | **Non** (ni décodage ni encodage) | Oui, accéléré NVIDIA |
| AAC sous Linux | Non | Non plus (limite Linux des deux éditions) |

Pour du 720p publicitaire ou social, le gratuit couvre le besoin réel ;
Studio ne se justifie que pour un besoin nommé (IA, bruit, codecs Linux,
plus que l'UHD, scripting). Ne jamais payer sans accord explicite.

## Config PC adaptée recommandée (à donner telle quelle)

- **Minimum officiel Linux** : Rocky Linux 8.6, 32 Go de RAM, GPU discret
  ≥ 4 Go VRAM OpenCL 1.2 / CUDA 12.8, pilote officiel récent, SSD rapide.
- **Confortable pour Fusion + 720p/1080p** : 32 Go de RAM (64 Go si comps
  Fusion lourdes ou 4K), GPU discret 8 Go de VRAM ou plus, CPU 8 cœurs
  récent, SSD NVMe avec au moins 100 Go libres pour cache et médias.
- **Alternative Windows** (souvent plus simple pour les codecs) :
  Windows 10/11 64 bits, 16 Go de RAM minimum officiel, 32 Go quand on
  utilise Fusion, GPU intégré ou discret ≥ 4 Go VRAM. Sous Windows, le
  gratuit décode les profils H.264/H.265 supportés par l'OS, ce qui évite
  le transcodage systématique exigé sous Linux gratuit.
- **Alternative Mac** : Apple Silicon, macOS 15 ou plus, 8 Go minimum,
  16 Go avec Fusion ; H.264/H.265 accélérés GPU même en gratuit.

## Flux de travail 720p sans filigrane (Linux gratuit)

1. **Transcoder les sources** que Resolve Linux gratuit ne lit pas
   (MP4 H.264/H.265 + AAC de téléphone = cas typique) en DNxHR + PCM :
   `ffmpeg -i entree.mp4 -c:v dnxhd -profile:v dnxhr_hq -c:a pcm_s16le -pix_fmt yuv422p sortie.mov`
   Fichiers plus gros : prévoir le disque, garder les originaux intacts.
2. **Projet** à la résolution de livraison : 1280×720 (horizontal) ou
   720×1280 (vertical), cadence fixe (25 ou 30 i/s), espace Rec.709.
3. **Montage** page Edit : voix off d'abord sur la piste audio, images
   calées sur la voix (jamais l'inverse), marqueurs sur les mots clés,
   coupes franches, aucun temps mort entre les segments.
4. **Synchro voix** page Fairlight : forme d'onde visible, niveaux
   régularisés, voix jamais découpée mot à mot (cela la fait bégayer) ;
   ce sont les images et les titres qui se calent sur la prise entière.
   L'isolation de voix IA est Studio : en gratuit, nettoyer la prise à
   la source ou avec ffmpeg avant import.
5. **Étalonnage** page Color : nœuds en chaîne (correction d'entrée,
   balance, look, sortie), scopes Waveform/Vectorscope, contrôle peau
   sur un plan visage. Pour appliquer un LUT ou un grade .drx sur toute
   une timeline, voir la skill `resolve-color-grade`.
6. **Habillage** page Fusion : voir `davinci-fusion-motion-design`.
   Avant l'export, vérifier qu'aucun effet marqué Studio n'est actif.
7. **Export** page Deliver : sous Linux gratuit, exporter un master
   **DNxHR (MOV) + PCM**, puis encoder le MP4 final avec ffmpeg
   (H.264, AAC, loudnorm) à la taille et au débit visés. Sous Windows
   ou Mac gratuit, l'export MP4 H.264 direct est possible ; vérifier
   quand même résolution, cadence et absence de filigrane sur le fichier
   final avec ffprobe et un visionnage complet.
8. **Livraison** : annoncer durée, résolution, taille mesurées et lien
   de téléchargement direct ; ne jamais déclarer « sans filigrane » sans
   avoir regardé l'export final, début et fin compris.

## Pièges fréquents

- Filigrane surprise = effet Studio touché ; le retirer, réexporter.
- Clip téléphone « sans son » sous Linux = AAC non supporté, transcoder.
- Timeline en DCI 4K 4096 px = au-delà du plafond gratuit UHD 3840 px.
- Promettre du scripting Python en gratuit : impossible depuis la 21.1.
- Installer sous Ubuntu en croyant au support officiel : seul Rocky
  Linux 8.6 est supporté ; tout le reste est communautaire et fragile.
- Confondre Fusion (page gratuite dans Resolve) et Fusion Studio
  (application autonome payante) : pour l'utilisateur, la page suffit.
