---
name: dia-dialogue-clonage-consenti
description: "Use when generating English multi-speaker dialogue with Dia audio-prompt voice conditioning from consented references. Not for French, nor unconsented voices. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Dia — dialogue cloné consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when generating English multi-speaker dialogue with Dia audio-prompt voice conditioning from consented references. Not for French, nor unconsented voices.

## Licence exacte vérifiée

Dia (nari-labs/dia) : Apache-2.0 code et poids Dia-1.6B (LICENSE du repo et cartes modèle apache-2.0, vérifié 2026-12-12). Codecs tiers avec leurs licences (DAC MIT pour Dia 1).

## Source

Repo officiel nari-labs/dia, lu 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA recommandé, modèle 1.6B. Installation depuis GitHub (pas de PyPI officiel). Aucun compte en local ; poids Hugging Face.

## Étapes

1. Écrire le dialogue avec balises [S1]/[S2] et cues non verbales documentées comme (laughs), (coughs) avec parcimonie.

2. Clonage : préfixer la transcription exacte de la référence consentie (5-10 s conseillées, ~86 tokens/s) au texte, passer audio_prompt.

3. Fixer le seed pour la constance quand il n'y a pas de référence.

4. Générer des échanges courts, assembler, vérifier les tours de parole.


## Paramètres réels

model.generate(texte, audio_prompt=...) selon version ; balises [S1]/[S2] ; seed ; ne pas utiliser l'ancien nom de paramètre déprécié.


## Pièges

Anglais uniquement pour Dia 1. Sans référence ni seed, voix différentes à chaque run. Cues non verbales abusives = effet comique involontaire.


## Critères qualité

Naturel du dialogue, constance des locuteurs, intelligibilité, timing des réactions.


## Limites

Excellent pour sketch/dialogue EN consenti sous Apache ; pas pour voix off FR.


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
