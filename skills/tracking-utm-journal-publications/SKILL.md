---
name: tracking-utm-journal-publications
description: Construire des liens UTM propres et tenir le journal de publications (date WAT, réseau, compte, URL réelle, fichier, légende, métriques à relever) pour savoir ce qui a été publié où et ce que ça a rapporté. Activer pour « lien de suivi », « UTM », « journal des publications », « on a publié quoi déjà ? ». Ne pas activer pour l'analyse marketing complète ni pour les statistiques d'un site. Voisines : analytics-tracking, conversion-tracking, social-media-matrix-tracker-template.
---

# Tracking UTM et journal de publications

## UTM : convention unique et lisible
Format : ?utm_source={reseau}&utm_medium={format}&utm_campaign={serie_ou_offre}&utm_content={partie_ou_variante}
Exemples :
- Site [boulangerie] depuis Instagram : utm_source=instagram&utm_medium=reel&utm_campaign=[boulangerie]-noel&utm_content=pack-7-saveurs
- Chaîne WhatsApp depuis Facebook : utm_source=facebook&utm_medium=post&utm_campaign=histoires-[nom]&utm_content=ep01-p8
Règles : minuscules, tirets, aucun accent, aucun espace, aucune donnée personnelle dans les paramètres. Un lien par destination : ne jamais réutiliser le même UTM sur deux réseaux.
## Quand l'UTM ne sert à rien
- Lien dans une légende Instagram non cliquable : mettre le lien en bio ou en story avec sticker, et le dire.
- Numéro WhatsApp : le suivi se fait par le message pré-rempli (« Bonjour, je viens de la vidéo… »), pas par UTM.
## Journal de publications (modèle, compatible PUBLISHED.md existant)
```markdown
## {SERIE} {PARTIE} — « {titre} »
- Publiée : {date} {heure} WAT
- Instagram : {url_reelle} (vérifiée en relecture)
- Facebook : {url_reelle} (vérifiée en relecture)
- Fichier : {nom} ({duree} s, {resolution}, {taille})
- Cover : {nom_cover}
- Légende : {premiere_ligne}
- Commentaire épinglé : {texte_ou_non}
- Métriques à relever : 1 h / 24 h / 7 j (vues, partages, enregistrements, commentaires, abonnés)
```
## Discipline du journal
- Écrire l'URL seulement après relecture en direct ; jamais d'URL devinée.
- Noter aussi les échecs et reports, avec la raison : un journal qui ne montre que des succès ment.
- Un seul journal par série ou marque ; ne pas disperser dans cinq fichiers.
- Le journal existant workspace/[chaine]/PUBLISHED.md reste la référence des [chaîne] : y ajouter, ne pas le remplacer.
## Lecture des résultats
Comparer à périmètre égal : même réseau, même créneau, même format. Un lien cliqué ne vaut pas une commande ; pour [boulangerie], relier UTM et commandes WhatsApp déclarées, sans inventer d'attribution.

## Procédure pas à pas
1. Choisir campagne et contenu en minuscules avec tirets.
2. Générer un UTM distinct par réseau et par format.
3. Vérifier que le lien final ouvre la bonne page.
4. Journaliser la publication après relecture en direct.
5. Noter les heures de relevé métriques : 1 h, 24 h, 7 jours.
6. Relier clics et commandes déclarées sans inventer d'attribution.
## Erreurs fréquentes
- Même UTM réutilisé sur deux réseaux : source illisible.
- Accents ou espaces dans les paramètres.
- Données personnelles dans un lien de suivi.
- URL journalisée avant vérification en direct.
- Journal dispersé dans plusieurs fichiers contradictoires.

## Livraison attendue
- Le résultat principal en premier, prêt à utiliser, sans préambule inutile.
- Le réseau et le compte exact concernés, écrits en toutes lettres.
- L'heure proposée ou réelle en WAT quand le temps compte.
- Les réserves et limites en phrases courtes, jamais cachées en note de bas de page.
- Ce qui reste à décider par [nom], formulé en une seule question si possible.
- Aucun chiffre sans source ; « non mesuré » quand la donnée manque.
- Aucune promesse de vues, d'abonnés ou de classement.
## Articulation avec les autres skills du groupe
- Description et légende se préparent avant le tableau de validation.
- Le commentaire épinglé se prépare en même temps que la légende.
- La matrice des réseaux dit où l'on peut réellement publier.
- Le tracking et le journal commencent dès la première publication vérifiée.
- Les métriques alimentent le calendrier du mois suivant.
- Les garde-fous comptes priment sur toutes les autres étapes en cas de conflit.

## Garde-fous permanents (contexte [nom], Bénin)
- Délégation active : Instagram @[compte] et Facebook [nom] [nom] pour [chaîne], 2 posts/jour, parties vérifiées seulement.
- TikTok @[compte] : rien ne part avant le feu vert explicite de [nom] pour la première vidéo (prévue 15 déc.) ; aucun engagement simulé ou automatisé, jamais.
- [boulangerie] : aucune publication Facebook/Instagram sans accord explicite nommant les comptes ; le nom personnel de [nom] n'apparaît dans aucune publication [boulangerie], contact affiché « [boulangerie] » uniquement.
- PlugKit est en pause : ne pas proposer carte bancaire ni abonnement comme étape par défaut.
- Ne jamais inventer prix, dates, liens, statistiques ou résultats ; écrire « non mesuré » quand la donnée manque.
- Horaires en WAT (Africa/Porto-Novo) ; créneaux [chaîne] : matin 9h-11h fort, après-midi 15h-17h fort, soir 18h-20h faible sur ce compte.
- Avant d'affirmer « publié », relire la publication en direct et donner l'URL réelle.
