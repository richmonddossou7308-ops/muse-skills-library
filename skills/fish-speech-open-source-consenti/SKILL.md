---
name: fish-speech-open-source-consenti
description: "Use when self-hosting Fish Speech/OpenAudio to clone your own/consented voice and checking its current community licence. Not for hosted-service resale, nor any unconsented voice. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Fish Speech open source — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when self-hosting Fish Speech/OpenAudio to clone your own/consented voice and checking its current community licence. Not for hosted-service resale, nor any unconsented voice.

## Licence exacte vérifiée

Fish Audio Community License v1.0 (13 oct. 2026, fichier LICENSE du repo fishaudio/fish-speech, lu 2026-12-12) : recherche/non commercial libre ; commercial libre seulement si revenu annuel < 500 000 USD ; service hébergé pour tiers toujours soumis à licence séparée. Certains poids (ex. S2-Pro) restent sous Fish Audio Research License : vérifier la carte du poids exact. Ce n'est plus Apache-2.0 sur main.

## Source

Repo officiel fishaudio/fish-speech LICENSE et cartes modèles, lus 2026-12-12. Complète fish-audio-tts (voie hébergée) par le volet auto-hébergé et licence. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA selon modèle (les gros modèles récents demandent beaucoup de VRAM) ; vérifier les prérequis du checkpoint choisi. Aucun crédit en local, mais licence à respecter.

## Étapes

1. Lire LICENSE du repo et la carte du poids exact avant téléchargement ; noter la version et la date.

2. Vérifier le seuil de revenu et l'interdiction de service hébergé par rapport au projet réel.

3. Préparer référence consentie propre + transcription si l'interface la demande.

4. Générer des tests courts, mesurer VRAM et temps, puis seulement produire.


## Paramètres réels

Référence audio/texte selon version ; paramètres d'échantillonnage de la version installée ; ne jamais exposer l'instance en API publique sans licence séparée.


## Pièges

Confondre anciennes versions Apache-2.0 et licence actuelle. Poids sous Research License utilisés en commercial. Service hébergé déguisé en usage interne.


## Critères qualité

Qualité et similarité, langues réellement supportées par le checkpoint, coût GPU mesuré, conformité licence écrite dans le dossier projet.


## Limites

Pour un petit créateur sous le seuil, commercial possible hors hébergement ; au-delà ou en SaaS, licence Fish Audio requise.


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
