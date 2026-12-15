---
name: f5-tts-clonage-consenti
description: "Use when testing high-fidelity zero-shot cloning of your own/consented voice with F5-TTS flow matching, mainly English/Chinese checkpoints. Not for commercial use of released weights, not a native French solution, nor any unconsented voice. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# F5-TTS — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when testing high-fidelity zero-shot cloning of your own/consented voice with F5-TTS flow matching, mainly English/Chinese checkpoints. Not for commercial use of released weights, not a native French solution, nor any unconsented voice.

## Licence exacte vérifiée

Code SWivid/F5-TTS : MIT. Poids pré-entraînés publiés : CC-BY-NC-4.0 (non commercial, attribution), à cause des données Emilia — vérifié README officiel et carte SWivid/F5-TTS. Un checkpoint communautaire français hérite en général de cette restriction : vérifier sa carte avant tout usage payant.

## Source

Repo officiel SWivid/F5-TTS et carte Hugging Face, lus 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA fortement recommandé (inférence flow matching itérative, lente sur CPU). VRAM exacte selon checkpoint/précision : mesurer, ne pas promettre. Aucun compte en local.

## Étapes

1. Préparer référence propre de quelques secondes + sa transcription exacte (requise par l'interface officielle).

2. Choisir le checkpoint en lisant sa licence ; pour du français, vérifier qu'un finetune FR existe et sa licence.

3. Générer phrase par phrase, garder la même référence pour toute la voix off.

4. Comparer au moins deux réglages de pas d'inférence sur la même phrase avant de produire en masse.


## Paramètres réels

ref_audio + ref_text (transcription exacte) ; gen_text ; paramètres d'inférence exposés par la CLI/Gradio officielle (pas de diffusion, guidage) selon version — relever les valeurs par défaut de la version installée, ne pas recopier de valeurs d'un tutoriel.


## Pièges

Transcription de référence approximative = prosodie faussée. Checkpoint EN/ZH sur texte FR = accent et phonèmes faux. Licence NC oubliée = risque commercial réel.


## Critères qualité

Similarité de timbre, fluidité sans bégaiement, prononciation des noms, constance entre phrases, temps de génération mesuré.


## Limites

Poids NC : prototypes et projets personnels seulement. Pas de français natif dans le checkpoint de base officiel.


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
