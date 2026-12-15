---
name: spark-tts-clonage-consenti
description: "Use when testing Spark-TTS zero-shot cloning or voice creation in Chinese/English. Not for commercial use of released weights, not for French, nor unconsented voices. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Spark-TTS — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when testing Spark-TTS zero-shot cloning or voice creation in Chinese/English. Not for commercial use of released weights, not for French, nor unconsented voices.

## Licence exacte vérifiée

Code SparkAudio/Spark-TTS : Apache-2.0. Poids Spark-TTS-0.5B : CC-BY-NC-SA-4.0 (licence mise à jour depuis Apache, carte Hugging Face, vérifié 2026-12-12) : non commercial, partage à l'identique. Ne pas annoncer Apache pour les poids.

## Source

Repo officiel SparkAudio/Spark-TTS et carte du modèle, lus 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU recommandé, modèle 0.5B sur Qwen2.5. Aucun compte en local.

## Étapes

1. Clonage : référence consentie + transcription, texte cible ZH/EN.

2. Création de voix : paramètres genre/hauteur/débit documentés, sans référence — utile pour voix fictive originale.

3. CLI python -m cli.inference ou WebUI selon README, versions figées.

4. Mesurer qualité avant tout usage ; rappeler la licence NC des poids.


## Paramètres réels

--text, --prompt_text, --prompt_speech_path, --model_dir, --save_dir selon CLI officielle ; sortie 16 kHz documentée.


## Pièges

Licence NC-SA oubliée. FR non supporté. Projet peu actif : figer l'environnement.


## Critères qualité

Similarité ZH/EN, naturel, limites 16 kHz sur voix off premium.


## Limites

Prototype et voix fictive non commerciale ; pas pour pubs payantes avec ces poids.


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
