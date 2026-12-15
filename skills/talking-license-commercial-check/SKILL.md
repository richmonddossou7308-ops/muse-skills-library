---
name: talking-license-commercial-check
description: >-
  Use when checking whether a talking-avatar model can be used commercially: code licence versus weights licence, detector dependencies, territory limits and watermark terms. Not for legal advice or choosing artistic quality. Real people only with documented consent.
---

# Talking Licence Commercial Check


## Trois licences à séparer

- Code du dépôt, poids du modèle, et composants dépendants
  (détecteur de visage, modèle de base vidéo).
- Exemple connu : LivePortrait est MIT mais son détecteur
  InsightFace est non-commercial selon les revues de dépôts
  — vérifier le composant réellement utilisé.
- Exemple connu : Wav2Lip est non-commercial ; Sonic renvoie
  l'usage commercial vers l'API Tencent Cloud selon sa doc
  publique.
- Exemple connu : HunyuanVideo-Avatar relève d'une licence
  communautaire Tencent avec exclusions territoriales
  rapportées (UE, Royaume-Uni, Corée du Sud) — lire le texte
  officiel avant tout usage.

## Cas plus propres, à revérifier

- EchoMimicV3 et InfiniteTalk sont rapportés Apache-2.0 code
  et poids dans les revues de fin 2026 ; Hallo2 est rapporté
  MIT.
- EchoMimicV2, en revanche, est présenté comme recherche
  académique sans licence de poids claire : ne pas
  extrapoler la licence de V3 à V2.
- Apache-2.0 et MIT autorisent en général l'usage commercial
  avec conservation des mentions ; garder les fichiers de
  licence avec le projet.

## Vérification pratique

1. Ouvrir le dépôt officiel : LICENSE, README, carte du
  modèle sur le hub de poids.
2. Noter date de vérification, version et lien exact dans la
  fiche projet.
3. Vérifier les poids de base (par exemple Wan2.1 pour
  plusieurs modèles) et leurs propres conditions.
4. Vérifier les conditions de l'hébergeur si l'inférence
  passe par une API payante : filigrane, droits sur la
  sortie, conservation des données.
5. En cas de doute non résolu par les textes : traiter comme
  non-commercial et changer de modèle.

## Consentement et droits voisins

- Licence du modèle ne donne aucun droit sur le visage ou la
  voix : consentement documenté de la personne réelle,
  séparément.
- Musique, fond, tenue et texte ont leurs propres droits ;
  les vérifier avant publication commerciale.
- Ne pas présenter un plan gratuit filigrané comme gratuit
  sans filigrane ; ne pas contourner un paiement ou un
  filigrane.

## Pièges

- Se fier à un article comparatif sans ouvrir la licence
  officielle.
- Confondre open source du code et liberté commerciale des
  poids.
- Oublier qu'un changement de version peut changer la
  licence.

## Critères de sortie

- Statut commercial écrit par modèle et version, avec date
  et source officielle ; doute = non-commercial.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
- Ce skill est une méthode de vérification, pas un avis
  juridique.
