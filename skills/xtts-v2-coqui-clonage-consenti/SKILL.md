---
name: xtts-v2-coqui-clonage-consenti
description: "Use when cloning your own/consented voice locally in French or cross-language with XTTS-v2 zero-shot from a short reference. Not for commercial ads with the released weights, nor for any unconsented voice. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# XTTS-v2 Coqui — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice locally in French or cross-language with XTTS-v2 zero-shot from a short reference. Not for commercial ads with the released weights, nor for any unconsented voice.

## Licence exacte vérifiée

Poids XTTS-v2 : Coqui Public Model License (CPML), usage non commercial uniquement (vérifié doc Coqui + carte Hugging Face coqui/XTTS-v2, license_name coqui-public-model-license). Le code Coqui TTS a sa propre licence : la vérifier séparément. Pour une pub payante, il faut une licence commerciale Coqui ou un autre modèle (Chatterbox MIT, OpenVoice MIT).

## Source

Doc officielle Coqui TTS (modèle xtts) et carte coqui/XTTS-v2, lues 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

CPU possible mais lent ; GPU NVIDIA recommandé pour un usage fluide. VRAM exacte non garantie par la doc lue : prévoir une carte moderne et mesurer. Modèle ~1,9 Go à télécharger. Aucun compte requis en local, aucun crédit.

## Étapes

1. Préparer 6 s ou plus de voix propre/consentie, mono, sans musique ni réverbération, transcript non requis.

2. Installer Coqui TTS dans un environnement isolé (ne pas exécuter de script tiers non relu).

3. Charger tts_models/multilingual/multi-dataset/xtts_v2, accepter les conditions CPML en connaissance de cause.

4. Générer avec speaker_wav (un ou plusieurs fichiers de référence) et language='fr' (ou 'en' pour cross-langue).

5. Découper le texte en phrases courtes, générer segment par segment, assembler et normaliser le volume.


## Paramètres réels

speaker_wav : référence(s) ; language : code parmi 17 langues documentées (en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko, hi selon version doc) ; sortie 24 kHz. Paramètres d'échantillonnage du modèle bas niveau : ne toucher qu'après un test de référence.


## Pièges

Référence bruitée = timbre sale et accent parasite. Textes longs = dérives, répétitions, fins tronquées. Chiffres et sigles à écrire en toutes lettres en français. Ne pas confondre licence du code et licence CPML des poids.


## Critères qualité

Écoute A/B référence vs clone sur même phrase ; intelligibilité des noms propres ; stabilité sur 3 phrases ; aucun artefact métallique gênant ; niveau homogène entre segments.


## Limites

Non commercial avec ces poids : pas pour les pubs [boulangerie] payantes. Qualité FR correcte mais datée face aux modèles 2025-2026. Pas de contrôle fin d'émotion documenté.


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
