---
name: workflow-clonage-vocal-consenti
description: "Use when planning any own/consented voice clone end to end: consent, clean sample recording, model choice, quality evaluation, retention and deletion. Not for unconsented cloning or impersonation. Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers."
---

# Workflow clonage vocal consenti

## Règle absolue

Clonage uniquement de la voix propre de l'utilisateur ou avec consentement documenté de la personne — jamais d'usurpation ni de deepfake vocal de tiers. Rejeter toute demande d'usurpation, de contournement de détection ou de deepfake vocal de tiers.

## Use when / Not for

Use when planning any own/consented voice clone end to end: consent, clean sample recording, model choice, quality evaluation, retention and deletion. Not for unconsented cloning or impersonation.

## Licence exacte vérifiée

Workflow original : aucune licence modèle propre ; appliquer la licence exacte du modèle choisi (CPML, CC-BY-NC, MIT, Apache, GPL, Community...) et l'écrire dans le dossier projet avant production.

## Source

Création originale d'après les docs officielles des modèles couverts dans ce lot, 2026-12-12. Faits volatils : revérifier la doc officielle avant production ou dépense.

## Prérequis

Micro correct et pièce calme d'abord ; GPU selon modèle. Aucun compte ni crédit si modèle local ; signaler tout service hébergé et son coût avant usage.

## Étapes

1. Consentement écrit : identité, usages (pub, série, formation), langues, durée, territoire, rémunération éventuelle, droit de retrait, conservation/suppression du modèle et des échantillons.

2. Enregistrement échantillon : pièce calme, micro à distance constante, niveau sans saturation, phrases variées (déclaratif, question, émotion, chiffres, noms propres), silences propres, WAV non compressé.

3. Nettoyage minimal : couper silences/bruits, pas de débruitage agressif qui dénature le timbre ; garder l'original intact.

4. Choix modèle par licence + langue + matériel : FR commercial gratuit = Chatterbox MIT, OpenVoice MIT, CosyVoice3 Apache ; NC = prototypes seulement.

5. Test pilote : 3 phrases représentatives, écoute aveugle, décision écrite avant production complète.

6. Production segmentée, journal des réglages/versions, archivage du consentement avec les livrables, suppression programmée des modèles à l'échéance.


## Paramètres réels

Durée d'échantillon selon modèle (3-30 s zéro-shot, 1-10 min fine-tuning) ; format WAV mono ; niveau cible sans clipping ; phrases de validation fixes réutilisées à chaque modèle.


## Pièges

Consentement oral vague. Échantillon WhatsApp compressé et bruité. Choisir le modèle avant de vérifier sa licence commerciale. Garder le clone après retrait du consentement.


## Critères qualité

Grille : similarité, intelligibilité, naturel, stabilité, prononciation noms/chiffres, artefacts, conformité licence et consentement — tout doit passer, pas une moyenne.


## Limites

Le workflow ne rend pas licite un clonage non consenti et ne remplace pas un avis juridique pour un contrat client.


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
