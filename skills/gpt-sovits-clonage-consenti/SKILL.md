---
name: gpt-sovits-clonage-consenti
description: "Use when cloning your own/consented voice with GPT-SoVITS zero-shot (5 s) or few-shot fine-tuning (about 1 min) in its WebUI/API. Not for unconsented voices; check French quality before promising it. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# GPT-SoVITS — clonage consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when cloning your own/consented voice with GPT-SoVITS zero-shot (5 s) or few-shot fine-tuning (about 1 min) in its WebUI/API. Not for unconsented voices; check French quality before promising it.

## Licence exacte vérifiée

Repo RVC-Boss/GPT-SoVITS : MIT (vérifié sur le repo officiel). Vérifier séparément la provenance/licence des poids de base téléchargés et des données d'entraînement avant un usage commercial.

## Source

Repo officiel RVC-Boss/GPT-SoVITS, lu 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA recommandé, surtout pour le fine-tuning ; inférence plus légère. VRAM selon version (v2/v2Pro/v3/v4) : mesurer. WebUI locale, aucun compte.

## Étapes

1. Zero-shot : fournir ~5 s de référence propre + son texte, générer un test court.

2. Few-shot : préparer ~1 min ou plus de voix consentie découpée en segments courts transcrits, via les outils de préparation du WebUI (séparation, découpe, ASR) en relisant les transcriptions.

3. Fine-tuner GPT puis SoVITS selon la doc de la version, en gardant un jeu de phrases de validation jamais entraîné.

4. Générer par phrases, comparer zero-shot vs fine-tuné à l'aveugle avant de choisir.


## Paramètres réels

Référence 3-10 s en pratique ; top_k, top_p, temperature du GPT (défauts documentés dans les guides : les relever dans le WebUI installé) ; vitesse de parole ; langue du texte et de la référence séparées pour le cross-lingue.


## Pièges

Transcriptions ASR fausses = prononciations apprises fausses. Trop d'epochs sur 1 min = sur-apprentissage et voix robotique. Le français n'est pas la langue forte historique du projet : tester avant de vendre.


## Critères qualité

Similarité, intelligibilité FR/EN, stabilité des fins de phrase, absence de boucles, comparaison honnête zero-shot vs fine-tuné.


## Limites

Entraînement = temps GPU et rigueur données. Ne jamais entraîner sur la voix d'un client sans consentement écrit couvrant entraînement, conservation et suppression du modèle.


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
