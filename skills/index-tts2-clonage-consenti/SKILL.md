---
name: index-tts2-clonage-consenti
description: "Use when cloning your own/consented voice with IndexTTS2 emotion/timbre disentanglement and duration control, English/Chinese first. Not for unconsented voices, not a French-first choice. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# IndexTTS2 — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice with IndexTTS2 emotion/timbre disentanglement and duration control, English/Chinese first. Not for unconsented voices, not a French-first choice.

## Licence exacte vérifiée

Modèle : bilibili Model Use License Agreement (pas MIT, pas Apache — les résumés qui disent Apache sont faux) ; code sous MIT selon les analyses du repo. Conditions notables lues : licence séparée si >100 M utilisateurs actifs mensuels ou >1 milliard RMB de revenu annuel ; interdiction d'utiliser modèle/sorties pour améliorer un autre modèle IA hors exceptions ; contact commercial recommandé par le README. Vérifié 2026-12-12 sur les sources du repo index-tts/index-tts.

## Source

Repo officiel index-tts/index-tts et licence bilibili, lus via sources 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA, installation via uv selon README officiel. Aucun compte en local.

## Étapes

1. Référence consentie unique, propre, quelques secondes.

2. Séparer timbre (référence voix) et émotion (référence émotion ou vecteur 8 émotions : happy, angry, sad, afraid, disgusted, melancholic, surprised, calm) avec intensité 0-1.

3. Utiliser le contrôle de durée quand la synchro vidéo l'exige, tester l'effet sur le naturel.

4. Valider EN/ZH ; pour le FR, ne pas promettre sans test concluant.


## Paramètres réels

spk_audio_prompt ; émotion par audio ou vecteur ; durée cible selon API de la version ; relever les signatures exactes du README installé.


## Pièges

Licence bilibili ignorée = risque. Émotion forte = timbre déformé. Sites tiers non officiels signalés par l'équipe : ne télécharger que depuis le repo officiel.


## Critères qualité

Découplage émotion/timbre réel, durée respectée, intelligibilité, similarité.


## Limites

Très intéressant pour doublage EN/ZH expressif ; pour le FR commercial, préférer Chatterbox/OpenVoice/CosyVoice3 sauf preuve contraire.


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
