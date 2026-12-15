---
name: clonage-cross-langue-fr-en
description: "Use when making your own/consented French voice speak English (or reverse) with cross-lingual cloning models. Not for unconsented voices or promising a native accent. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Clonage cross-langue FR vers EN consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when making your own/consented French voice speak English (or reverse) with cross-lingual cloning models. Not for unconsented voices or promising a native accent.

## Licence exacte vérifiée

Dépend du modèle : XTTS-v2 CPML non commercial, Chatterbox Multilingual MIT, OpenVoice V2 MIT, CosyVoice3 Apache-2.0 (vérifiés dans leurs skills respectives). Choisir selon l'usage commercial réel.

## Source

Création originale d'après docs officielles XTTS/Chatterbox/OpenVoice/CosyVoice, 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU selon modèle ; référence FR propre de la voix consentie ; texte EN relu par un anglophone si diffusion publique.

## Étapes

1. Enregistrer la référence dans la langue source avec des phrases neutres et variées.

2. Générer d'abord une phrase EN courte de test avec chaque modèle candidat, même texte, même référence.

3. Écouter accent, phonèmes difficiles (th, r, voyelles), noms propres ; écrire les noms en phonétique seulement si le modèle le supporte.

4. Produire par phrases, garder un glossaire de prononciations validées, faire relire les sous-titres EN séparément.

5. Annoncer honnêtement un accent français assumé si le clone le conserve : c'est souvent un atout d'identité.


## Paramètres réels

language='en' avec speaker_wav FR (XTTS) ; language_id='en' (Chatterbox) ; base EN + timbre FR (OpenVoice) ; inference_cross_lingual (CosyVoice).


## Pièges

Traduction mot à mot = prosodie fausse. Référence FR émotionnelle forte = EN théâtral. Promettre un accent natif américain/britannique sans preuve d'écoute.


## Critères qualité

Compréhension par un anglophone sans sous-titres, identité vocale reconnaissable, prononciation des mots-clés, naturel du rythme.


## Limites

Le timbre se transfère mieux que l'accent ; certains modèles anglicisent, d'autres gardent l'accent source.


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
