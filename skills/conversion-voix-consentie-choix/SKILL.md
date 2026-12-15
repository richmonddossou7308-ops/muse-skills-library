---
name: conversion-voix-consentie-choix
description: "Use when deciding between TTS cloning, zero-shot voice conversion and trained conversion for your own/consented voice. Not for impersonation or unconsented target voices. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Conversion de voix consentie — choisir la méthode

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when deciding between TTS cloning, zero-shot voice conversion and trained conversion for your own/consented voice. Not for impersonation or unconsented target voices.

## Licence exacte vérifiée

Méthodes comparées : RVC MIT, Seed-VC GPL-3.0, so-vits-svc AGPL-3.0, OpenVoice MIT ; TTS cloné selon modèle (MIT/Apache/CPML/NC). Vérifier la licence de l'outil finalement choisi.

## Source

Création originale d'après docs officielles RVC, Seed-VC, so-vits-svc, OpenVoice, 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

Conversion : une performance source enregistrée + référence ou dataset cible consenti. GPU recommandé. Aucun compte en local.

## Étapes

1. Si le texte seul existe : TTS cloné zéro-shot ou fine-tuné.

2. Si une bonne prise parlée/chantée existe et seul le timbre doit changer : conversion de voix, timing et jeu préservés.

3. Zéro-shot (Seed-VC, OpenVoice) pour aller vite ; entraîné (RVC, so-vits-svc) pour fidélité durable sur un personnage récurrent.

4. Tester sur 20 s représentatives avec les mêmes réglages de hauteur avant de convertir un épisode entier.

5. Documenter consentement source et cible : les deux voix sont concernées.


## Paramètres réels

Transposition en demi-tons selon écart source/cible ; index_rate RVC ; référence 1-30 s Seed-VC ; embedding OpenVoice. Un paramètre à la fois pendant les tests.


## Pièges

Convertir une voix source non consentie vers une cible consentie reste un problème. Musique dans la source non séparée = artefacts. Hauteur source hors tessiture cible = voix forcée.


## Critères qualité

Mots et timing intacts, timbre cible, hauteur naturelle, artefacts, synchro labiale si vidéo.


## Limites

La conversion garde les défauts de la prise source ; elle ne crée pas une meilleure interprétation.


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
