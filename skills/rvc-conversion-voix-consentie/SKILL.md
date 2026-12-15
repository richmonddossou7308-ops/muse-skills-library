---
name: rvc-conversion-voix-consentie
description: "Use when converting a performance recording into your own/consented target timbre with RVC trained on consented data. Not for impersonating third parties or training on unconsented voices. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# RVC — conversion de voix consentie

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when converting a performance recording into your own/consented target timbre with RVC trained on consented data. Not for impersonating third parties or training on unconsented voices.

## Licence exacte vérifiée

RVC-Project/Retrieval-based-Voice-Conversion-WebUI : MIT (repo officiel, vérifié 2026-12-12). La licence couvre le code, pas les droits sur la voix cible : consentement toujours requis. Vérifier la provenance des poids de base (HuBERT/RMVPE) utilisés.

## Source

Repo officiel RVC-Project, lu 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA pour entraînement et inférence confortable. Données cible : le projet annonce de bons modèles avec <=10 min de voix ; qualité croissante avec données propres. Aucun compte en local.

## Étapes

1. Constituer le dataset cible consenti : voix seule, propre, variée en intonations, découpée et nettoyée.

2. Entraîner le modèle + construire l'index de retrieval (faiss) selon le WebUI.

3. Convertir une prise source (parlée/chantée) en réglant transposition de hauteur selon écart source/cible.

4. Comparer index rate et réglages sur le même extrait, garder la prise source comme référence de timing.


## Paramètres réels

f0 method (RMVPE recommandé dans l'écosystème), index_rate, transpose (demi-tons), protect des consonnes selon WebUI installé ; relever les défauts de la version.


## Pièges

Dataset avec musique/réverbération = timbre sale. Transposition oubliée entre voix graves/aiguës = artefacts. Modèles de voix de célébrités téléchargés = interdit ici.


## Critères qualité

Timbre cible reconnaissable, mots intacts, hauteur musicale juste, artefacts minimaux sur sibilantes.


## Limites

Conversion, pas TTS : il faut une performance source. Idéal pour garder le jeu d'acteur et changer le timbre consenti.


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
