---
name: so-vits-svc-chant-consenti
description: "Use when training a singing voice conversion model on your own/consented singing data with so-vits-svc. Not for cloning a real singer without consent, nor for TTS. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# so-vits-svc — chant converti consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when training a singing voice conversion model on your own/consented singing data with so-vits-svc. Not for cloning a real singer without consent, nor for TTS.

## Licence exacte vérifiée

so-vits-svc (svc-develop-team) : AGPL-3.0 (repo officiel, vérifié 2026-12-12), copyleft fort incluant l'usage réseau. Repo amont archivé (4.1-Stable) : forks communautaires à auditer. Aucun droit sur la voix cible sans consentement.

## Source

Repo svc-develop-team/so-vits-svc, lu 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

GPU NVIDIA, Python ancien épinglé par la doc (3.8.9 recommandé dans les guides), dataset chant propre conséquent pour un bon modèle. Aucun compte en local.

## Étapes

1. Dataset cible consenti : chant seul, sec, aligné, varié en hauteur, droits écrits.

2. Prétraiter (découpe, f0, features SoftVC/HuBERT selon version), entraîner, valider sur phrases chantées hors dataset.

3. Convertir une prise source en réglant transposition et réglages d'inférence du fork choisi.

4. Mixer avec prudence : la conversion ne corrige ni fausse note source ni mauvais timing.


## Paramètres réels

Speaker id, transpose, réglages f0 et bruit selon version/fork ; relever la config exacte, les forks divergent.


## Pièges

AGPL ignorée en service en ligne. Fork non audité = risque sécurité/qualité. Dataset faible = voix robotique et hauteur instable.


## Critères qualité

Justesse, timbre, intelligibilité des paroles, artefacts sur vibrato et consonnes.


## Limites

Historique et puissant pour le chant consenti, mais RVC/Seed-VC sont souvent plus simples à maintenir.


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
