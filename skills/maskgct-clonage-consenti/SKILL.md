---
name: maskgct-clonage-consenti
description: "Use when researching MaskGCT non-autoregressive zero-shot cloning in English/Chinese. Not for commercial use of released weights, nor unconsented voices. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# MaskGCT — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when researching MaskGCT non-autoregressive zero-shot cloning in English/Chinese. Not for commercial use of released weights, nor unconsented voices.

## Licence exacte vérifiée

Code Amphion (open-mmlab/Amphion) : MIT. Poids amphion/MaskGCT : CC-BY-NC-4.0 (carte modèle, entraîné sur Emilia), vérifié 2026-12-12. Non commercial pour les poids publiés.

## Source

Repo officiel open-mmlab/Amphion et carte amphion/MaskGCT, lus 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU requis, installation lourde (plusieurs checkpoints d'étapes, espeak-ng, versions anciennes épinglées). VRAM importante : mesurer. Aucun compte en local.

## Étapes

1. Installer seulement le sous-ensemble MaskGCT si possible, environnement Python isolé aux versions du README.

2. Référence consentie propre + texte, langues EN/ZH d'abord.

3. Contrôler la durée de sortie quand l'interface le permet, tester le naturel.

4. Documenter la licence NC dans le dossier avant tout test client.


## Paramètres réels

Prompt audio/texte et langue cible selon l'implémentation Amphion installée ; sortie 24 kHz ; ~1,01 B paramètres annoncés.


## Pièges

Installation fragile, dépendances anciennes. Confondre MIT du toolkit et NC des poids. FR non natif.


## Critères qualité

Similarité, durée contrôlée, intelligibilité, coût d'installation réel.


## Limites

Valeur surtout recherche/comparaison ; pour produire, préférer des modèles FR sous licence permissive.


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
