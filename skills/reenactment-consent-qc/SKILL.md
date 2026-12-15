---
name: reenactment-consent-qc
description: >-
  Consent, provenance and quality-control checklist before publishing any face reenactment or talking portrait. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use before generating or publishing reanimated faces. Not for evading detection, impersonation, or removing watermarks.
---

# Reenactment Consent and QC Checklist
## But
Porte de contrôle avant génération et avant publication d'un visage réanimé: consentement, provenance, licence, qualité, transparence.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne pour l'image, la voix et le texte prononcé. Refuser usurpation, contournement de détection, suppression de filigrane, et tout scénario faisant croire à une déclaration réelle non tenue.
## Avant génération
- [ ] Identité source: soi, fictif/IA, ou autorisation écrite archivée avec périmètre et durée.
- [ ] Voix: même vérification que l'image; une voix clonée exige son propre consentement.
- [ ] Texte: la personne a approuvé ce qu'on lui fait dire, ou le personnage est clairement fictif.
- [ ] Driving: le conducteur a aussi consenti à l'usage de sa performance.
- [ ] Licence modèle + composants (détecteur, base diffusion, encodeur audio) compatible avec l'usage, commercial ou non.
- [ ] Aucune demande de contournement: pas de suppression de filigrane, pas d'évitement de détection, pas de fausse preuve.
## Pendant génération
- [ ] Même source/cadrage/config pour toute la série: cohérence personnage.
- [ ] Segment test 5 s sur le passage le plus difficile avant rendu long.
- [ ] Journal: modèle, version, checkpoint, paramètres, seed, GPU, date.
- [ ] Export 720p, aucun filigrane ajouté par nous; conserver les mentions de transparence requises par la plateforme.
## QC visuel frame par frame
- [ ] Identité stable du début à la fin, pas de morphing vers le conducteur.
- [ ] Lèvres synchrones en lecture muette, plosives fermées, pas de retard constant.
- [ ] Yeux: clignements naturels, regard cohérent, pas d'œil qui fond.
- [ ] Dents/langue plausibles, menton et bord de visage sans seam.
- [ ] Fond et épaules stables, pas de smearing en rotation.
- [ ] Audio propre, niveau constant, mux sans décalage.
## Avant publication
- [ ] Étiquetage IA/transparence selon règles de la plateforme et du pays.
- [ ] Légende ne présentant pas la vidéo comme un enregistrement réel.
- [ ] Droit de retrait: savoir qui peut demander le retrait et comment l'exécuter.
- [ ] Archivage: consentement, journal modèle, fichier final, version publiée.
## Signaux d'arrêt immédiat
Personne réelle identifiable sans autorisation, texte politique/financier/médical mis dans sa bouche, demande de cacher l'origine IA là où la transparence est requise, licence non commerciale pour une pub.
## Alternative sûre
Personnage fictif/IA assumé, voix de synthèse autorisée, ou tournage réel de la personne consentante.
## Modèle de journal minimal
- Personnage: nom fictif ou identité consentante, source image archivée.
- Autorisation: date, périmètre, durée, canaux de publication.
- Voix: origine, autorisation séparée si clonée ou imitée.
- Modèle: nom, version, licence, composants tiers.
- Paramètres: config, seed, poids, résolution, durée.
- Validation: qui a vu le test, qui a approuvé la publication.
## Contrôles par canal
- Réseaux sociaux: étiquetage IA de la plateforme activé si requis.
- Publicité: licence commerciale du modèle et droit à l'image publicitaire.
- Interne: accès restreint, pas de diffusion externe par défaut.
- Archive: consentement et journal conservés avec le fichier final.
## Retrait et correction
- Contact de retrait identifié avant publication.
- Procédure de suppression sur chaque canal listée.
- Version corrigée revalidée comme une nouvelle publication.
- Relire la légende de publication avant envoi, pas après.
- Vérifier que les sous-titres ne changent pas le sens approuvé.
- Garder une copie du fichier publié exactement tel quel.
