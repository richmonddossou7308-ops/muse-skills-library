---
name: evaluation-qualite-clone-vocal
description: "Use when evaluating your own/consented voice clone before publishing: listening tests, intelligibility, similarity, stability and licence check. Not for scoring unconsented clones or evading detection. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Évaluation qualité d'un clone vocal consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when evaluating your own/consented voice clone before publishing: listening tests, intelligibility, similarity, stability and licence check. Not for scoring unconsented clones or evading detection.

## Licence exacte vérifiée

Méthode originale, aucun modèle imposé ; les outils ASR/similarité éventuels ont leurs propres licences à vérifier avant usage commercial.

## Source

Création originale, cohérente avec les docs des modèles du lot, 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

Casque correct, phrases de test fixes, si possible 2-3 auditeurs dont un qui connaît la voix réelle. Aucun GPU requis pour l'écoute ; ASR local optionnel.

## Étapes

1. Jeu de test fixe : phrase neutre, phrase émotionnelle, chiffres/prix, noms propres, phrase longue, question.

2. Écoute aveugle A/B : référence réelle vs clone, ordre aléatoire, notes séparées similarité/intelligibilité/naturel.

3. Transcription du clone par ASR ou auditeur : compter les mots faux, surtout prix, dates, noms — zéro tolérance sur les prix en pub.

4. Stabilité : même phrase générée 3 fois, paragraphes longs, fins de phrases, constance du volume.

5. Contrôle final : consentement, licence du modèle, mention IA si la plateforme ou le client l'exige, archivage des réglages.


## Paramètres réels

Échelle simple 1-5 par critère, seuil de publication décidé avant l'écoute ; WER ASR seulement comme signal, pas comme vérité ; similarité d'embedding seulement en complément de l'écoute humaine.


## Pièges

Tester uniquement la phrase qui marche. Auditeur unique qui a produit le clone. Confondre belle voix générique et ressemblance à la personne consentie.


## Critères qualité

Publication seulement si : prix/noms exacts, voix reconnaissable, aucun artefact gênant au casque et sur haut-parleur téléphone, licence et consentement en règle.


## Limites

Une bonne note ne prouve ni consentement ni conformité commerciale ; les deux se vérifient sur documents.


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
