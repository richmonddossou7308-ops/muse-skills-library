---
name: cosyvoice-clonage-consenti
description: "Use when cloning your own/consented voice with Alibaba CosyVoice zero-shot/streaming, CosyVoice 3 for French. Not for unconsented voices; read the repo disclaimer before commercial use. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# CosyVoice — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice with Alibaba CosyVoice zero-shot/streaming, CosyVoice 3 for French. Not for unconsented voices; read the repo disclaimer before commercial use.

## Licence exacte vérifiée

Code et poids CosyVoice2-0.5B / Fun-CosyVoice3 : Apache-2.0 (repo FunAudioLLM/CosyVoice, cartes Hugging Face apache-2.0, vérifié 2026-12-12). Le README porte aussi un disclaimer d'usage académique : le lire et le signaler avant un usage commercial.

## Source

Repo officiel FunAudioLLM/CosyVoice (redirige QwenAudio) et cartes modèles, lus 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA recommandé ; modèle 0.5B, streaming possible. Dépendances lourdes (sous-modules) : environnement isolé, versions figées. Aucun compte en local ; l'API Alibaba Cloud est une autre voie, payante.

## Étapes

1. Choisir la génération : CosyVoice2 (ZH/EN/JA/KO, dialectes) ou CosyVoice3 (9 langues dont FR, EN, DE, ES, IT, RU, JA, KO, ZH).

2. Zero-shot : texte cible + texte de référence + wav de référence (~3 s minimum annoncé, plus propre = mieux).

3. Cross-lingue : utiliser l'appel inference_cross_lingual documenté, référence FR vers texte EN par exemple.

4. Instruct : instruction en langage naturel pour style/émotion quand la version le supporte, tester sur phrase courte.


## Paramètres réels

AutoModel(model_dir=...) ; inference_zero_shot(texte, prompt_text, prompt_wav) ; inference_cross_lingual ; inference_instruct2 selon version ; sortie 24 kHz (CosyVoice2). Relever les signatures exactes de la version installée.


## Pièges

Prompt_text différent de l'audio de référence = qualité dégradée. Installation fragile (sous-modules, versions torch). FR seulement à partir de CosyVoice3 : ne pas promettre du FR avec CosyVoice2.


## Critères qualité

Similarité, prononciation FR, latence streaming si visée, stabilité longue phrase, artefacts de fin.


## Limites

Excellent candidat gratuit commercial sous Apache-2.0 si l'installation tient ; sinon repli Chatterbox/OpenVoice MIT.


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
