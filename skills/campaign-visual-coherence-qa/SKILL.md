---
name: campaign-visual-coherence-qa
description: |
  Use when checking that a whole campaign set (site hero, posters, banners, social, video covers) is visually coherent: same tokens, logo variant rules, price/CTA consistency and a contact-sheet review. Not for creating the individual assets, not for brand strategy, not for performance/analytics of the campaign.
---

# Campagne — cohérence visuelle QA

Use when checking that a whole campaign set (site hero, posters, banners, social, video covers) is visually coherent: same tokens, logo variant rules, price/CTA consistency and a contact-sheet review.

Not for creating the individual assets, not for brand strategy, not for performance/analytics of the campaign.

## Principe
Une campagne se juge en planche-contact, pas asset par asset : tous les visuels côte à côte à taille miniature doivent sembler de la même famille en 3 secondes.

## Grille de contrôle
| Axe | Vérification |
|---|---|
| Couleurs | uniquement les tokens du kit (grep hex + œil) |
| Logo | bonne variante selon fond, zone de protection respectée, jamais déformé |
| Typographie | mêmes familles/graisses, hiérarchie constante |
| Prix/CTA/contact | identiques et exacts partout, même formulation |
| Photo | même traitement (lumière, fond, cadrage), produits réels |
| Formes | radius, ombres, glassmorphism seulement si demandé et partout pareil |
| Formats | safe zones respectées, rien de coupé ni couvert |
| Qualité | netteté, poids, aucun filigrane, aucune marque tierce usurpée |

## Méthode
1. Rassembler tous les exports finaux (pas les sources) en planche-contact HTML/PDF, miniatures + pleins formats.
2. Passer la grille axe par axe ; noter chaque écart avec l'asset fautif.
3. Corriger à la source (tokens/template), régénérer les déclinaisons — jamais retoucher un export isolé, sinon la prochaine déclinaison réintroduit l'écart.
4. Re-planche de contrôle après correction, validation finale avant publication.

## Signaux d'alerte fréquents
Deux nuances de la couleur primaire, prix écrit de trois façons, logo blanc sur fond clair, titre en police différente sur la story, photo produit détourée sur un visuel et fond d'origine sur l'autre.

## QA
- [ ] Planche-contact finale jointe au livrable
- [ ] Zéro écart ouvert sur la grille, ou écarts assumés listés
- [ ] Corrections faites aux tokens/templates, pas aux exports

## Exemple d'application
Lancement : hero site, affiche, story, bannière et couverture vidéo en planche-contact ; écarts de nuance et de prix corrigés aux tokens puis régénérés.

## En cas de blocage
Si un asset arrive d'un tiers hors kit, le refaire dans le système ou l'écarter ; ne pas publier un visuel discordant.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Planche-contact des exports finaux
2. [ ] Grille d'axes passée en entier
3. [ ] Écarts corrigés aux tokens/templates
4. [ ] Prix/CTA/contact identiques
5. [ ] Safe zones et qualité vérifiées
6. [ ] Validation finale avant publication

## Paramètres à confirmer avant production
- Source exacte des visuels (photo réelle, master logo, tokens) et droits d'usage.
- Formats et plateformes cibles, avec leurs limites de poids et safe zones du moment.
- Textes, prix et contacts exacts fournis par le client — jamais complétés par invention.
- Validation attendue : qui approuve, sur quelle planche de contrôle, avant quels exports.
- Version du brand kit utilisée, pour régénérer à l'identique si un écart est trouvé.

## Notes de production
- Travailler depuis les masters et les tokens, jamais depuis un export compressé ou une capture d'écran.
- Garder une planche de contrôle à jour : c'est elle qui est validée, pas un fichier isolé.
- Consigner les mesures (contraste, poids, dimensions) dans le livrable pour prouver la QA.
- En cas d'écart trouvé après livraison, corriger la source puis régénérer toutes les déclinaisons touchées.
- Archiver la version précédente avant remplacement ; ne jamais écraser la seule copie validée.
- Signaler explicitement toute limite (source basse résolution, droit manquant, format imposé) plutôt que la masquer.
