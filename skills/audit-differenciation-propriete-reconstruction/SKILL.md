---
name: audit-differenciation-propriete-reconstruction
description: "Auditer avant publication ou vente un produit reconstruit ou inspiré d'un logiciel, site ou jeu existant : marques, logos, textes, images, sons, polices, code, licences open source, conditions d'utilisation et risque de confusion. Use when: alternative à Adobe ou à un SaaS, clone assumé, remake de jeu, produit inspiré prêt à publier ou vendre. Not for: avis juridique définitif, ni régulariser une copie déjà faite d'éléments protégés."
---

# Audit de différenciation et de propriété — reconstruction

Cet audit ne rend pas un produit « légal » par magie. Il repère ce qui doit
être remplacé, documenté ou soumis à un avis juridique avant publication,
surtout commerciale. Il complète la méthode de reconstruction propre.

## Inventaire à produire

1. Nom du produit, nom de domaine, slogans, logos, icônes, mascotte.
2. Tous les textes visibles : menus, boutons, aide, erreurs, page de vente.
3. Images, illustrations, photos, vidéos, sons, musiques, voix, polices.
4. Code : parties écrites, bibliothèques, exemples repris, généré par IA.
5. Données : exemples, niveaux, modèles, gabarits, listes, bases de test.
6. Références au produit d'origine : comparatifs, mots-clés, captures,
   noms de formats, mentions « compatible avec ».

## Contrôles par famille

### Marques et confusion

- Le nom ressemble-t-il à la marque d'origine, visuellement ou phonétiquement ?
- Le logo, les couleurs dominantes et la mise en page créent-ils une
  impression d'origine officielle ?
- La page de vente laisse-t-elle croire à une affiliation inexistante ?
- Les mentions comparatives sont-elles factuelles, datées et sans logo tiers ?
- Un fork d'un projet open source a-t-il retiré nom et logos quand la
  licence ou la politique de marque l'exige ?

### Droit d'auteur et assets

- Chaque asset a une origine écrite : créé, libre avec licence nommée,
  acheté, ou fourni par l'utilisateur avec droits confirmés.
- Aucune capture, photo, illustration, musique ou texte du tiers dans le
  produit, la documentation publique ou la publicité.
- Les polices sont libres ou licenciées pour l'usage réel, y compris
  l'embarquement dans une app ou un PDF vendu.
- Les gabarits et exemples ne reproduisent pas ceux du produit d'origine.
- Le code généré a été relu ; aucune sortie manifestement copiée d'un
  dépôt tiers sans licence compatible ne subsiste.

### Licences open source

- Liste des dépendances avec licence, version et notices à conserver.
- Compatibilité entre licences copyleft et modèle de distribution choisi.
- Code source à publier quand une licence l'exige, dans les délais prévus.
- Assets embarqués d'un projet libre : ils peuvent garder leurs propres
  licences, différentes de celle du code.

### Conditions et protections techniques

- Aucun contournement de DRM, connexion, anti-triche, paywall ou limite
  technique n'a été nécessaire pour obtenir le résultat.
- Aucune donnée personnelle, clé, compte partagé ou contenu d'utilisateur
  tiers dans les tests et exemples.
- Les formats de fichiers visés sont ouverts ou lus avec des fichiers
  appartenant à l'utilisateur ; la compatibilité annoncée est mesurée.

## Classement des constats

- **Bloquant** : logo ou nom du tiers, asset copié, code sans licence,
  contournement technique, confusion d'origine probable. Remplacer avant
  toute publication.
- **À documenter** : asset libre sans registre, licence non listée,
  comparatif sans date, compatibilité non testée. Corriger la preuve.
- **À surveiller** : ressemblance fonctionnelle forte, marché identique,
  nom générique proche. Différencier davantage ou avis juridique.
- **Sain** : élément original ou libre, origine et licence écrites.

## Corrections types

1. Renommer et redessiner l'identité plutôt que « légèrement modifier ».
2. Réécrire les textes depuis la fonction, jamais par synonymes d'un texte
   copié ligne à ligne.
3. Recréer illustrations, sons et exemples, ou passer à des banques libres
   documentées.
4. Retirer captures et logos tiers de la publicité ; montrer son produit.
5. Réduire les promesses : « lit les fichiers X testés » plutôt que
   « remplace entièrement le produit Y ».

## Rapport final

- Tableau constat, gravité, preuve, correction, état après correction.
- Registre des licences et origines joint au projet.
- Liste des incertitudes restantes, sans les maquiller en certitudes.
- Recommandation explicite : publier, publier après corrections, ou avis
  juridique local avant vente quand la proximité est forte.
- Rappel : cet audit est une hygiène de production, pas un avis d'avocat,
  et les règles varient selon le pays de vente.

## Voisines

- `reconstruction-clean-room-inspiration` : construire proprement dès le
  départ pour éviter la plupart de ces constats.
- `securite-logiciels-clones-alternatives-legales` : évaluer un clone ou
  un annuaire d'alternatives existant.
