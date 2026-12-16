---
name: portrait-plein-corps-duo-vectoriel-marque
description: "Use when: créer, à partir d'une photo de référence consentie, un portrait hyper-réaliste plein corps en studio adossé à un mur clair, avec à côté sur le mur un portrait vectoriel noir et blanc du même sujet et le nom de marque + appel à l'action en texte exact, pour branding personnel et réseaux sociaux. Not for: headshot LinkedIn cadré épaules (ai-headshot-studio), stratégie de marque personnelle (personal-brand), affiche produit/prix, identité d'une tierce personne sans consentement, ni sosie ou usurpation."
---

# Portrait plein corps + duo vectoriel mural + marque

Composition signature en deux registres du même sujet : à gauche (ou
au premier plan) la personne réelle en plein corps, hyper-réaliste,
adossée à un mur clair ; sur le mur, à côté d'elle, son portrait
vectoriel stylisé noir et blanc avec accents géométriques ; sous le
graphique, le nom de marque en très grand et un appel à l'action en
plus petit. Le prompt d'origine de ce type fige souvent un nom et un
slogan tiers : ici tout est paramétré, rien n'est repris tel quel.

## Entrées requises, questions minimales

Ne générer qu'avec ces entrées ; si l'une manque, poser une seule
question groupée, pas un interrogatoire :

1. **Photo de référence du sujet** : photo de [nom], ou d'une
   personne avec consentement documenté pour cet usage précis.
   Jamais une célébrité, un inconnu ou l'identité d'un créateur
   tiers republiée comme celle de [nom].
2. **Tenue** : celle de la photo jointe, ou description exacte.
   Respecter coupe, couleurs et matières ; n'inventer ni marque, ni
   logo, ni texte sur les vêtements.
3. **Nom de marque exact** et **appel à l'action exact**, fournis
   par l'utilisateur, recopiés lettre par lettre (casse, accents,
   espaces). Aucun prix, contact, date ou promesse inventés.
4. **Format annoncé avant génération** : par défaut vertical
   4:5 ou 9:16 pour réseaux sociaux ; préciser la taille cible et
   l'usage (post, couverture, image de base vidéo).

## Construction du prompt, par variables

Assembler le prompt dans cet ordre, en remplaçant les variables :

- Sujet et identité : « même personne que la photo de référence,
  même visage, même carnation, même coiffure, aucun embellissement
  qui change l'identité, pas de sosie ».
- Corps et pose : plein corps visible de la tête aux chaussures,
  debout décontracté contre un mur lisse gris très clair, mains
  dans les poches, une jambe croisée devant l'autre, posture
  détendue et confiante, proportions naturelles.
- Tenue : `[TENUE]` exactement comme la référence ; accessoire
  seulement s'il est demandé, par exemple montre connectée carrée
  au poignet gauche, écran sobre sans logo ni texte lisible.
- Lumière : studio professionnel, lumineuse mais douce, ombres
  courtes et propres, clarté premium, peau naturelle non plastique.
- Duo mural : sur le mur, à côté du sujet, portrait vectoriel
  stylisé noir et blanc du même visage, formes géométriques
  modernes, contours nets, cohérent avec la photo (même coiffure,
  même angle reconnaissable), sans concurrencer le sujet réel.
- Texte : sous le graphique, `[NOM DE MARQUE]` en gras propre très
  grand, `[APPEL À L'ACTION]` en plus petit dessous ; deux lignes
  maximum, aucun autre texte dans l'image.
- Ambiance : branding personnel moderne, minimaliste, premium,
  contraste net, composition épurée, beaucoup d'espace négatif,
  aucun filigrane.

Variantes sobres si demandées : mur blanc cassé ou beige clair au
lieu du gris, accent géométrique d'une seule couleur, sujet à
droite et graphique à gauche, version sans appel à l'action.
Une seule variante par génération, annoncée avant.

## Budget texte et lisibilité téléphone

- Nom de marque : viser 20 caractères maximum en une ligne ; au-delà,
  proposer deux lignes ou un nom court validé, jamais tronquer.
- Appel à l'action : 30 caractères maximum, une seule idée.
- Contraste texte/mur mesuré à l'œil sur vignette taille téléphone :
  si le nom n'est pas lisible en miniature, agrandir ou foncer,
  pas ajouter d'effets.
- Marges de sécurité : texte et visage hors des zones couvertes par
  l'interface des réseaux (haut et bas en 9:16).

## Contrôle qualité, rejet et régénération ciblée

Vérifier l'image produite avant de la présenter, point par point :

1. **Visage** : même personne que la référence, pas de dérive d'âge,
   de carnation ou de traits ; le portrait vectoriel est bien le
   même sujet, pas un visage générique.
2. **Mains et poches** : mains réellement dans les poches, aucun
   doigt surnuméraire, aucune main fondue dans le tissu ; montre
   au bon poignet, forme carrée, sans texte inventé.
3. **Jambes et chaussures** : croisement plausible, deux jambes,
   chaussures entières dans le cadre, sol et ombre cohérents.
4. **Texte exact** : relire le nom et l'appel à l'action lettre par
   lettre contre les entrées ; une seule lettre fausse = rejet.
   Si le modèle échoue deux fois sur le texte, générer sans texte
   puis composer le texte proprement par-dessus, plutôt que
   régénérer en boucle.
5. **Coins et filigrane** : quatre coins inspectés, aucun filigrane,
   aucun logo tiers, aucun texte parasite.
6. **Débordement** : rien de coupé (tête, pieds, graphique, texte),
   composition équilibrée en miniature téléphone.

Rejet = régénération ciblée d'un seul défaut à la fois, en gardant
les entrées verrouillées ; ne jamais présenter une image défectueuse
comme validée. Dire honnêtement ce qui reste imparfait.

## Livraison et réutilisation

- Livrer avec un lien direct téléchargeable, format et dimensions
  mesurés annoncés ; la prévisualisation du chat échoue souvent.
- Publier seulement après validation de l'image exacte et du texte
  exact par [nom] ; aucun compte social touché sans son accord
  nommant le compte.
- Image de base réutilisable ensuite en image-vers-vidéo vertical
  720×1280 si demandé : recadrer sans couper pieds ni texte, ou
  régénérer au format vidéo dès le départ si l'usage est connu.
- Conserver photo source, entrées exactes et prompt final avec
  l'image livrée, pour reproduire la même identité plus tard.
