---
name: ad-banner-format-matrix
description: |
  Use when producing a paid/organic ad banner set from one master creative: standard display sizes, social formats, safe zones, file-weight limits and one message per banner with exact price/CTA. Not for video ads (motion skills), not for organic social posts, not for landing-page hero design.
---

# Bannières pub — matrice de formats

Use when producing a paid/organic ad banner set from one master creative: standard display sizes, social formats, safe zones, file-weight limits and one message per banner with exact price/CTA.

Not for video ads (motion skills), not for organic social posts, not for landing-page hero design.

## Matrice de formats
| Famille | Tailles | Note |
|---|---|---|
| Display | 300×250, 728×90, 160×600, 300×600, 320×50 | poids souvent ≤ 150 Ko |
| Social carré/portrait | 1080×1080, 1080×1350 | fil Facebook/Instagram |
| Story/Reels | 1080×1920 | safe zones interface haut/bas |
| Paysage | 1200×628, 1920×1080 | liens, YouTube, écrans |

## Méthode master → déclinaisons
1. Concevoir le master au format le plus contraint en information (carré), puis **recomposer** chaque format (pas d'étirement, pas de recadrage qui coupe produit/prix).
2. Un seul message par bannière : produit réel + bénéfice + prix exact + CTA (« Commander », « Voir le catalogue ») + logo. Tout le reste sort.
3. Hiérarchie constante : produit > prix > titre > logo > CTA, aux mêmes rôles de couleur du kit sur tous les formats.
4. Petits formats (320×50, 728×90) : version simplifiée logo + prix + CTA seulement.
5. Export PNG/JPEG/WebP selon plateforme, poids vérifié un par un ; HTML5 seulement si demandé et sans script tiers.

## Règles
- Prix et contacts exacts fournis, jamais inventés ni arrondis « promo » sans source.
- Texte ≥ 11 px au format final, contraste ≥ 4.5:1 ; pas de texte collé aux bords (marge 5 %).
- Aucun filigrane, aucune marque tierce, pas de faux bouton système ni de fausse notification.
- Nommer `banner-{campagne}-{taille}.{ext}` et livrer la planche de contrôle de toute la matrice.

## QA
- [ ] Chaque format regardé à taille réelle, rien de coupé
- [ ] Poids par fichier sous la limite plateforme
- [ ] Prix/CTA identiques partout, un seul message

## Exemple d'application
Promo pack : master carré produit+prix+CTA, décliné 1080×1350, story safe-zone, 1200×628 et 300×250 simplifié ; poids vérifiés un par un.

## En cas de blocage
Si un format impose un poids très bas, réduire la photo (WebP, moins de détails) avant de toucher à la lisibilité du prix.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Matrice de formats complète
2. [ ] Un message par bannière
3. [ ] Prix/CTA exacts et identiques
4. [ ] Poids par fichier vérifiés
5. [ ] Petits formats simplifiés
6. [ ] Planche de contrôle jointe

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
