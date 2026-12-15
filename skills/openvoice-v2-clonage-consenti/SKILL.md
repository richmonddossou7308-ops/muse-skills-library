---
name: openvoice-v2-clonage-consenti
description: "Use when cloning your own/consented voice tone color with OpenVoice V2 plus MeloTTS base speech, including native French. Not for unconsented voices; note the built-in watermark behaviour. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# OpenVoice V2 — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice tone color with OpenVoice V2 plus MeloTTS base speech, including native French. Not for unconsented voices; note the built-in watermark behaviour.

## Licence exacte vérifiée

OpenVoice V1 et V2 : MIT, usage commercial libre (README officiel myshell-ai/OpenVoice, depuis avril 2024 ; cartes myshell-ai/OpenVoiceV2 license: mit). MeloTTS, le TTS de base V2, est aussi MIT. Vérifié 2026-12-12.

## Source

Repo officiel myshell-ai/OpenVoice et carte OpenVoiceV2, lus 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

Petit modèle (convertisseur ~131 Mo) : CPU envisageable, GPU accélère. Aucun compte en local. Télécharger les checkpoints depuis la source officielle/Hugging Face myshell-ai.

## Étapes

1. Générer la parole de base avec MeloTTS dans la langue cible (FR natif en V2 : EN, ES, FR, ZH, JA, KO).

2. Extraire l'embedding de timbre (speaker embedding) depuis la référence consentie propre, idéalement plusieurs phrases claires.

3. Convertir le timbre avec ToneColorConverter : audio source + embedding source + embedding cible.

4. Écouter et ajuster : si le timbre est faible, améliorer la référence avant de toucher aux paramètres.


## Paramètres réels

se_extractor.get_se(référence, converter, vad=True) ; convert(audio_src_path, src_se, tgt_se, output_path, message) ; tau de conversion selon version (défaut documenté dans le code). Le convertisseur embarque un watermark audio (wavmark) par défaut : le signaler à l'utilisateur, ne pas chercher à le contourner pour tromper.


## Pièges

Base MeloTTS de mauvaise prosodie = clone plat, la conversion ne crée pas l'émotion. Référence courte/bruitée = timbre générique. Projet peu actif récemment : figer les versions qui marchent.


## Critères qualité

Timbre reconnaissable, français intelligible, prosodie naturelle, constance sur un paragraphe, watermark connu et assumé.


## Limites

Qualité souvent inférieure aux gros modèles récents, mais licence MIT et FR natif en font un candidat sérieux pour un usage commercial gratuit.


## Éthique et traçabilité

- Consentement écrit avant échantillon, entraînement ou conversion ; périmètre, durée et suppression précisés.

- Mentionner la voix synthétique quand la plateforme, le client ou la loi l'exige ; ne jamais la faire passer pour un enregistrement réel d'un tiers.

- Journaliser modèle, version, licence, référence utilisée et réglages pour pouvoir reproduire ou retirer le clone.

- Aucun script tiers exécuté sans relecture ; aucun compte, crédit ou paiement sans accord explicite de l'utilisateur.

- Signaler GPU, VRAM et temps mesurés plutôt que promis.

## Préparation du texte
- Écrire les chiffres, prix, dates et sigles en toutes lettres dans la langue cible.
- Une phrase par segment de génération ; éviter les parenthèses longues.
- Garder la ponctuation qui guide la prosodie : virgules, points, questions.
- Préparer un glossaire de prononciation pour les noms propres du projet.
- Relire le texte à voix haute avant génération pour repérer les phrases impossibles.
- Versionner le script : chaque audio livré doit correspondre à un texte daté.

## Production
- Générer d'abord un pilote court et le faire valider avant la série complète.
- Garder la même référence, le même modèle et les mêmes réglages pour toute une voix.
- Nommer les fichiers par segment et par version, jamais par écrasement silencieux.
- Normaliser le volume entre segments sans écraser la dynamique naturelle.
- Écouter au casque puis sur haut-parleur de téléphone, le support réel du public.
- Archiver script, consentement, licence du modèle et réglages avec les livrables.

## Dépannage
- Timbre faible : améliorer la référence avant de pousser les paramètres.
- Prononciation fausse : réécrire le mot en phonétique simple et retester isolément.
- Fins de phrase tronquées : raccourcir les segments et ajouter une ponctuation finale.
- Artefacts métalliques : vérifier saturation et bruit de la référence, puis baisser l'expressivité.
- Voix instable d'un segment à l'autre : figer seed et réglages, régénérer le segment fautif seul.
- Lenteur ou mémoire GPU insuffisante : réduire la longueur des segments et mesurer avant de changer de modèle.

## Décision de publication
- Consentement écrit présent et couvrant cet usage précis.
- Licence du modèle compatible avec l'usage réel, commercial ou non.
- Prix, dates et noms propres prononcés exactement.
- Mention de voix synthétique ajoutée si requise.
- Plan de retrait : savoir supprimer modèle, embeddings et échantillons sur demande.
