---
name: typography-scale-brand-kit
description: |
  Use when defining a brand type system: display/body/price fonts, fluid size scale with clamp(), weights, line-height, and rules for French accents, prices and phone numbers across site, app and posters. Not for choosing a logo lettering (use logo-design), not for long-form editorial layout (use documents skill), not for font licensing advice beyond checking the licence.
---

# Typographie — échelle et règles du kit

Use when defining a brand type system: display/body/price fonts, fluid size scale with clamp(), weights, line-height, and rules for French accents, prices and phone numbers across site, app and posters.

Not for choosing a logo lettering (use logo-design), not for long-form editorial layout (use documents skill), not for font licensing advice beyond checking the licence.

## Choix des familles
Maximum 2 familles + 1 chiffres si besoin. Locales et libres de droits d'usage commercial vérifiés : Inter (texte/UI), Montserrat/Poppins (titres), Bebas Neue (affiches/prix impact, jamais en texte courant). Vérifier la licence et la couverture des accents français (é è ê à ç ù œ) et du symbole FCFA/F avant adoption.

## Échelle fluide (site/app)
Base 16 px, ratio 1,25. En CSS `clamp(min, fluide, max)` pour éviter les sauts :
```css
--fs-h1:clamp(2rem,6vw,3.5rem); --fs-h2:clamp(1.5rem,4vw,2.25rem);
--fs-body:1rem; --fs-small:.875rem; --fs-price:clamp(1.25rem,3vw,1.75rem);
```
Interlignage : titres 1,05–1,15, texte 1,5–1,65. Longueur de ligne 55–75 caractères.

## Règles dures
- Prix : chiffres tabulaires (`font-variant-numeric:tabular-nums`), espace fine avant « F »/« FCFA », jamais de prix coupé en fin de ligne (`white-space:nowrap` sur le bloc prix).
- Téléphones : groupes lisibles tels que fournis, jamais reformulés ni inventés.
- Majuscules : réservées aux titres courts/étiquettes, `letter-spacing:.04em` ; jamais de paragraphe en capitales.
- Hiérarchie par taille + graisse + couleur, pas par soulignement (réservé aux liens).
- Affiche/vidéo 720p : titre ≥ 44 px à 720×1280 pour rester lisible sur téléphone ; texte jamais collé aux bords (marge ≥ 5 %).

## Chargement web
Woff2 auto-hébergés, `font-display:swap`, sous-ensemble latin-ext, précharger uniquement la graisse du titre hero. Deux graisses par famille suffisent (400/700, +800 titres si besoin).

## QA
- [ ] Accents et œ rendus dans chaque graisse utilisée
- [ ] Aucun débordement de texte à 360 px de large (tester le mot le plus long + prix)
- [ ] Une seule échelle dans tokens ; tailles ad hoc interdites

## Exemple d'application
Titres Montserrat 800, texte Inter 400/600, prix Poppins tabulaire « 500 F » insécable ; échelle clamp testée à 360 px et 1440 px.

## En cas de blocage
Si une police ne couvre pas un accent ou le œ, changer de famille avant production, pas caractère par caractère.
Toujours signaler la limite et le repli choisi dans le livrable ; ne jamais combler un manque par une donnée inventée (prix, contact, date, logo approximatif).

## Règles transverses
- Produits, lieux et personnes réels quand ils existent ; consentement pour les personnes identifiables.
- Aucun filigrane ajouté, aucun filigrane tiers retiré pour réutilisation, aucune marque tierce usurpée.
- Outils locaux gratuits d'abord (sharp, resvg, ImageMagick, Inkscape, vtracer, rembg) ; aucun compte, paiement ou clé requis.
- Vidéo associée éventuelle en 720p ; glassmorphism blanc seulement quand il est demandé.

## Checklist de livraison
1. [ ] Licences et accents vérifiés
2. [ ] Échelle clamp testée mobile/desktop
3. [ ] Prix insécables et tabulaires
4. [ ] Graisses limitées au nécessaire
5. [ ] Woff2 latin-ext auto-hébergés
6. [ ] Aucun débordement à 360 px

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
