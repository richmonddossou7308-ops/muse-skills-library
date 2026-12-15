---
name: og-social-image-template-system
description: |
  Use when building Open Graph and social share image templates (1200×630, square, story) generated from brand tokens with real photo, title and logo, plus the meta tags to serve them. Not for designing one-off social posts (use social-post skills), not for video thumbnails (use thumbnail skills), not for ad banners (use ad-banner-format-matrix).
---

# OG / social images — système de templates

Use when building Open Graph and social share image templates (1200×630, square, story) generated from brand tokens with real photo, title and logo, plus the meta tags to serve them.

Not for designing one-off social posts (use social-post skills), not for video thumbnails (use thumbnail skills), not for ad banners (use ad-banner-format-matrix).

## Formats
| Usage | Taille | Note |
|---|---|---|
| OG Facebook/LinkedIn/WhatsApp | 1200×630 | zone sûre centrale 1080×566 |
| Twitter/X large | 1200×628 | quasi identique, même template |
| Carré réseaux | 1080×1080 | déclinaison, pas recadrage sauvage |
| Story/Reels couverture | 1080×1920 | safe zones haut/bas (interface) |

## Template, pas image unique
Un gabarit HTML/SVG paramétré par les tokens du brand kit : fond (photo réelle voilée ou surface de marque), logo variante inversée en haut, titre ≤ 8 mots en display, sous-titre/prix exact si pertinent, accent en barre ou pastille. Générer par page/produit via rendu headless (Playwright screenshot) ou composition sharp (photo + SVG texte via resvg) — même résultat partout, zéro dérive manuelle.

## Règles
- Titre OG ≠ titre SEO mot pour mot : court, concret, bénéfice ou produit + lieu si local.
- Texte ≥ 48 px à 1200 de large ; contraste ≥ 4.5:1 sur la zone réelle.
- Photo réelle du produit/lieu ; jamais de visuel trompeur ni de prix inventé, prix affiché = prix réel du catalogue.
- Poids ≤ 300 Ko JPEG/WebP (WhatsApp compresse fort : tester l'aperçu réel).
- Aucun filigrane, aucun logo tiers usurpé.

## Meta à livrer avec
```html
<meta property="og:title" content="…"><meta property="og:description" content="…">
<meta property="og:image" content="https://…/og-1200x630.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
```
URL absolue obligatoire ; vérifier avec un débogueur de partage ou un envoi test avant annonce.

## QA
- [ ] Aperçu réel testé (WhatsApp + Facebook), rien de coupé
- [ ] Titre lisible en miniature 300 px de large
- [ ] Chaque page clé a son OG propre, pas le même partout

## Exemple d'application
Page produit partagée sur WhatsApp : photo réelle, nom du produit, prix exact, logo inversé — aperçu testé par envoi réel avant publication.

## En cas de blocage
Si la plateforme recadre, resserrer le contenu dans la zone sûre centrale et re-tester ; ne pas multiplier les formats au hasard.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Template paramétré par les tokens
2. [ ] Titre court et lisible en miniature
3. [ ] Prix exact si affiché
4. [ ] Poids sous 300 Ko
5. [ ] Meta og/twitter complètes
6. [ ] Aperçu réel testé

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
