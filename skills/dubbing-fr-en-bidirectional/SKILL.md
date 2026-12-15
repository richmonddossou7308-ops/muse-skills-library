---
name: dubbing-fr-en-bidirectional
description: "Use when dubbing French to English or English to French with register, names and timing control. Not for African-language dubbing or word-for-word translation."
---

# Doublage FR ↔ EN bidirectionnel

## Quand l'utiliser / Ne pas l'utiliser
- Use when : vidéo FR à doubler en EN (ou inverse) pour audience
  internationale, avec bouche visible ou voix off synchronisée.
- Not for : fon/yoruba/haoussa (ressources différentes), traduction écrite
  sans contrainte de durée, sous-titres seuls.
## Asymétries FR/EN à gérer
- L'anglais parlé est souvent plus compact : FR vers EN, risque de blancs ;
  EN vers FR, risque de débordement (souvent +10 à +20 % de caractères,
  variable selon registre : mesurer sur le pilote, ne pas généraliser).
- Nombres, prix en F CFA, numéros de téléphone : prononciation cible
  décidée explicitement, jamais laissée au TTS par défaut.
- Noms propres béninois (lieux, personnes, marques) : graphie phonétique
  testée sur le moteur TTS, glossaire figé avant production.
- Registre : tu/vous, argot, formules de politesse n'ont pas d'équivalent
  mécanique ; choisir le niveau cible et s'y tenir sur toute la série.
## Méthode
1. Transcrire et segmenter par souffle/phrase, pas par phrase écrite longue.
2. Traduire avec budget : caractères et syllabes par seconde du segment.
3. Lire à voix haute au chronomètre avant TTS : si un humain déborde,
   le TTS débordera aussi.
4. Générer TTS segment entier, mesurer durée réelle, ajuster texte si
   écart supérieur à 10 %, régénérer le segment entier.
5. Lip-sync seulement plans bouche visible ; sinon calage audio simple.
## Choix TTS FR/EN selon licence
- OpenVoice V2 + MeloTTS : MIT, conversion de timbre, FR et EN couverts.
- CosyVoice2 : Apache-2.0, cross-lingue FR/EN, GPU recommandé.
- XTTS-v2 : 17 langues dont FR/EN mais CPML non commerciale, sorties
  incluses : interdit pour pub/client monétisé sans licence commerciale.
- F5-TTS : poids CC-BY-NC-4.0, surtout EN/ZH : pas un choix FR principal.
## Pièges
- Faux amis et calques (« actually », « eventually », « sensible »).
- Accent cible incohérent d'un segment à l'autre (US puis UK).
- Garder les hésitations source dans la cible : sonne faux, manger du temps.
- Traduire les onomatopées et rires : garder l'audio original quand licite.
## Critères qualité
- Compréhension par locuteur natif cible sans sous-titres, test pilote.
- Zéro nom/prix/numéro altéré, vérification croisée texte contre audio.
- Durées segments dans la fenêtre à plus ou moins 10 % ou écart assumé.
## Limites honnêtes
- Humour, proverbes, jeux de mots : adaptation créative, pas équivalence.
- Voix clonée FR parlant EN garde un accent : l'assumer ou voix générique.

## Règles utilisateur non négociables
- Sortie vidéo 720p (720x1280 vertical ou 1280x720 paysage), jamais HD imposée.
- Aucun filigrane accepté : tout outil gratuit qui en incruste un est écarté,
  sauf accord explicite nommant cet outil et ce filigrane.
- La voix originale approuvée reste entière : ne jamais la découper mot à mot
  pour forcer une synchro, cela produit un bégaiement audible. On resynchronise
  l'image, le texte ou les segments entiers sur la voix, pas l'inverse.
- Consentement écrit de chaque personne dont on clone la voix ou dont on
  régénère le visage/bouche, avec périmètre (langues, durée, usage commercial).
  Sans consentement : voix générique licenciée, jamais imitation d'un tiers.
- Ne jamais inventer prix, noms, numéros, dates : les recopier caractère par
  caractère depuis la source approuvée et les vérifier à l'écoute finale.
- Signaler honnêtement GPU, crédits, files d'attente et limites de licence
  avant de lancer, pas après un échec.

## Livrables et traçabilité
- Fichier vidéo 720p final, audio doublé séparé en WAV, script cible approuvé.
- Rapport court : moteur et licence par étage, mesures QC, réserves connues.
- Segments sources et cibles archivés pour correction future sans tout refaire.
- Aucune publication avant validation explicite de la version exacte présentée.

## Faisabilité CPU sur la machine réelle (4 cœurs partagés, 7,8 Go RAM, ~2,1 Go dispo, aucun GPU)
- Règle : un seul modèle lourd à la fois, batch=1, segments courts, fermer le reste ;
  2,1 Go libres sont le vrai plafond, pas les 7,8 Go totaux. Mesurer RAM et temps
  sur pilote 30 s avant tout engagement de délai.
- FR/EN CPU : Whisper small int8 possible (1477 Mo RAM au benchmark officiel i7 8 threads, plus lent ici), Kokoro-82M/MeloTTS/Piper CPU réalistes, OpenVoice conversion légère mais pile PyTorch à tester en RAM.
- XTTS/F5/CosyVoice CPU : minutes par paragraphe, batch seulement, non réalistes en production ici ; GPU gratuit ou voix générique CPU.
