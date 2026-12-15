---
name: zonos-clonage-consenti
description: "Use when cloning your own/consented voice locally with Zyphra Zonos expressive TTS under Apache-2.0. Not for unconsented voices; verify French quality on the chosen checkpoint. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Zonos — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice locally with Zyphra Zonos expressive TTS under Apache-2.0. Not for unconsented voices; verify French quality on the chosen checkpoint.

## Licence exacte vérifiée

Zonos-v0.1 (transformer et hybrid 1.6B) et ZONOS3-Mini : Apache-2.0, poids inclus (cartes Zyphra Hugging Face license: apache-2.0, vérifié 2026-12-12).

## Source

Cartes officielles Zyphra/Zonos-v0.1-hybrid et Zyphra/ZONOS3-Mini, lues 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

Zonos-v0.1 : Linux, GPU NVIDIA récent 6 Go+ VRAM selon README. ZONOS3-Mini vise aussi navigateur WebGPU/MLX/ggml. Aucun compte en local ; Zyphra Cloud est payant et séparé.

## Étapes

1. Choisir checkpoint : v0.1 pour la qualité expressive, Mini pour le léger/on-device.

2. Référence consentie de 5-30 s propre ; embedding locuteur ou préfixe audio selon version.

3. Conditionner émotion, débit, hauteur via les paramètres documentés, un à la fois.

4. Tester le français sur phrases réelles du projet avant tout engagement.


## Paramètres réels

Speaker embedding / audio prefix ; conditionnements émotion, speaking rate, pitch std, qualité audio (v0.1) ; langue selon checkpoint (Mini annonce 43 langues : vérifier le FR réel).


## Pièges

eSpeak/phonémisation : noms propres FR à tester. Émotion poussée = caricature. Ne pas confondre annonce multilingue et qualité FR mesurée.


## Critères qualité

Expressivité sans perte d'intelligibilité, similarité, stabilité, temps/VRAM mesurés.


## Limites

Apache-2.0 propre pour le commercial ; qualité FR à prouver par test, pas par brochure.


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
