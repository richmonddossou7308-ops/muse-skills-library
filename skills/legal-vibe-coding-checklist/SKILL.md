# Legal — la checklist pour vibe coder sans amende

Source : guide Loucash « Légal — la checklist pour vibe coder sans amende » (France + Europe, guides.0xloucash.xyz, lu déc. 2026).

**Ce guide n'est PAS un conseil juridique.** Il le dit lui-même : checklist générale pour ne pas rater l'évident. Pour un cas précis, un avocat. Ne jamais présenter son contenu comme un conseil juridique ni comme une garantie de conformité.

**Cadre France + Europe** (LCEN, RGPD, CNIL, EAA). Tu es au Bénin : ne pas affirmer que ces obligations françaises/européennes s'appliquent telles quelles à tes sites et à tes ventes au Bénin. La checklist reste une bonne hygiène de base, mais le droit applicable localement n'est pas couvert par le guide — ne pas inventer de correspondance.

Utilise cette skill pour vérifier qu'un site ne rate pas l'évident côté légal, en n'appliquant que ce qui correspond au cas, avec une liste « à faire par un humain » pour le reste.

## Les 12 points de la checklist (avec la condition qui déclenche chacun)

1. **Mentions légales** — tout site, même un blog perso (LCEN) : nom, adresse, SIRET, directeur de publication, hébergeur — page dédiée, lien en pied de page.
2. **Politique de confidentialité** — dès qu'une donnée est collectée : formulaire, compte, newsletter (RGPD) : quelles données, pourquoi, combien de temps, qui y accède, comment exercer ses droits.
3. **Bandeau cookies** — dès qu'un traceur non essentiel : analytics, pixel, vidéo embarquée (CNIL). « Refuser » aussi visible que « Accepter », rien ne se charge avant le consentement, retrait possible.
4. **CGV** — si tu vends : prix TTC, livraison, **droit de rétractation 14 jours** + formulaire type, garanties légales.
5. **CGU** — si comptes utilisateurs ou service en ligne : règles d'usage, résiliation, responsabilité.
6. **Médiateur de la consommation** — si tu vends à des particuliers : nommé dans les CGV, avec son lien. Il exige une adhésion préalable à un médiateur agréé — on ne peut pas le choisir à ta place.
7. **Formulaires** — case de consentement **non pré-cochée**, lien vers la confidentialité, le minimum de champs.
8. **Scripts tiers** — analytics, pixels pub, YouTube, Google Fonts, cartes : chacun peut exiger un consentement.
9. **Accessibilité** — recommandé pour tous, obligatoire au-delà de 10 salariés et 2 M€ de CA (EAA, depuis juin 2025) : contraste 4,5:1 minimum (3:1 grands textes), texte alternatif sur chaque image, navigation clavier, labels sur chaque champ, un seul h1, liens au texte explicite, vidéos sous-titrées.
10. **Accessibilité aux agents IA** — si tu veux être trouvé par les IA : structure sémantique, `llms.txt` à la racine, robots.txt ouvert, sitemap.xml, métadonnées complètes, données structurées JSON-LD.
11. **Contenu** — tout site : pas de faux avis, pas de promesse chiffrée sans preuve, pas d'image sans droits.
12. **Coordonnées** — tout site : email fonctionnel, société, SIRET — visibles.

## La règle « n'appliquer que ce qui s'applique »

Un site vitrine sans formulaire, sans analytics, sans vidéo embarquée n'a pas besoin de bandeau cookies. Tu ne vends rien : pas de CGV, pas de médiateur. Dire pour chaque point s'il concerne le projet et pourquoi, passer au suivant sinon — pour ne pas alourdir tes sites inutilement.

## La méthode du guide (résumée, prompt non reproduit)

Questions à choix posées une par une (type de site, ce qu'on vend, à qui, statut, pays, données collectées, outils tiers, taille), puis vérification des réponses contre le code réel. Ensuite le chantier point par point, uniquement ce qui s'applique, avec 13 points détaillés (les 12 + « tout autre risque » : paiement sans facture, newsletter sans désinscription, mots de passe en clair, API dont les conditions interdisent l'usage). Livrable : liste des fichiers créés/modifiés, résumé des changements, liste « À FAIRE PAR UN HUMAIN » (identité, choix et adhésion au médiateur, vérification de l'hébergeur, relecture par un avocat avant mise en ligne si vente ou données sensibles), et points jugés non applicables avec la raison. Règle : ne rien supposer sur le statut ou l'activité, ne pas se contenter de modèles génériques — chaque texte doit refléter ce qui a été réellement trouvé dans le code.

## Ce qui se transpose chez toi

- Tes sites collectent des données (inscriptions au concours, paiement SASPay, formulaires) : la checklist donne l'ordre de marche — mentions légales, politique de confidentialité, formulaires avec consentement non pré-coché, inventaire des scripts tiers.
- Le point « Contenu » rejoint tes règles existantes : pas de faux avis, pas de promesse chiffrée sans preuve, pas d'image sans droits — exactement ta règle « ne pas inventer prix, contacts, dates, résultats ».
- Le `llms.txt` et les métadonnées pour que tes sites soient lisibles et cités par les agents IA.
- La liste « À FAIRE PAR UN HUMAIN » comme réflexe : certaines choses ne peuvent pas être décidées par l'IA.

## Limites

- Aucun montant d'amende n'est donné dans le guide : ne pas inventer de chiffre de sanction.
- Ne pas prétendre que la checklist a été appliquée à un site précis : elle a été lue, pas exécutée.
