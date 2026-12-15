# DNS email gratuit : SPF, DKIM, DMARC pour un domaine de marque

Configurer l'authentification email d'un domaine (SPF, DKIM, DMARC en mode observation puis rejet) pour que les messages de marque n'arrivent pas en spam, avec des outils gratuits.

## Quand activer / ne pas activer

Activer quand : emails de marque en spam, « configurer SPF DKIM DMARC », nouveau domaine VendPlus/[boulangerie].

Ne pas activer pour : l'envoi de masse ou le contournement des filtres anti-spam.

Skill voisine à préférer selon l'angle : domain-email-forwarding (redirection) ; ici l'authentification d'envoi complète.

## Règles non négociables

- Prix exacts partout : le prix cité égale le checkout de la boutique du pays ; flagship VendPlus 4 900 FCFA côté FR, devise locale côté EN.
- Aucune promesse de première place, de citation IA, de viralité ou de revenu ; annoncer des actions et des mesures datées.
- Aucun faux engagement : pas de bots, achats de vues/likes/followers, pods, faux avis, fermes de liens ni listes achetées.
- Consentement : messages et relances uniquement aux personnes opt-in, sortie simple et respectée.
- Aucun compte, paiement ou publication sans accord explicite du propriétaire nommant l'action.
- Pour [boulangerie], le nom personnel du vendeur n'apparaît jamais dans une publication ou fiche publique : la marque seule.
- Vidéo éventuelle en 720p, sans filigrane, lisible sans le son ; vérifier durée et fichier avant diffusion.

## Méthode pas à pas

### 1. Inventorier les émetteurs légitimes

Boîte de marque, outil de newsletter, plateforme de boutique : chaque émetteur réel, aucun autre.

Vérifier avant l'étape suivante : fait daté, source notée, prix comparé au checkout quand un prix est cité, lien testé sur mobile quand il y en a un.

### 2. Publier SPF sans dépasser les limites

Un seul enregistrement SPF, mécanismes limités, pas de +all ; vérifier la syntaxe avec un contrôleur gratuit.

Vérifier avant l'étape suivante : fait daté, source notée, prix comparé au checkout quand un prix est cité, lien testé sur mobile quand il y en a un.

### 3. Activer DKIM chez chaque émetteur

Clé publique publiée en DNS, sélecteur noté, signature testée sur un message réel reçu.

Vérifier avant l'étape suivante : fait daté, source notée, prix comparé au checkout quand un prix est cité, lien testé sur mobile quand il y en a un.

### 4. DMARC en observation d'abord

p=none avec rapports vers une boîte de marque, lecture des rapports deux semaines, puis quarantine/reject seulement si les émetteurs légitimes passent.

Vérifier avant l'étape suivante : fait daté, source notée, prix comparé au checkout quand un prix est cité, lien testé sur mobile quand il y en a un.

### 5. Tester de bout en bout

Envoi vers Gmail et Outlook, en-têtes vérifiés (SPF/DKIM/DMARC pass), résultat archivé daté.

Vérifier avant l'étape suivante : fait daté, source notée, prix comparé au checkout quand un prix est cité, lien testé sur mobile quand il y en a un.

## Critères de réussite

- SPF unique et valide, DKIM signé, DMARC publié
- Rapports DMARC lus avant tout durcissement
- Test réel reçu hors spam avec en-têtes pass

## Limites honnêtes

- L'authentification ne rend pas un envoi non consenti acceptable : consentement et désinscription restent obligatoires.
- Durcir DMARC trop tôt casse les émetteurs oubliés.

- Les règles des plateformes et des moteurs changent : re-vérifier la source officielle avant chaque lancement et dater la vérification.
- Les résultats SEO/GEO et d'affiliation se mesurent en semaines ; rapporter les chiffres réels, y compris à zéro.

## Suivi et décision

- Point de départ mesuré avant l'action : chiffres actuels datés, même à zéro.
- Période d'observation écrite à l'avance, assez longue pour le canal concerné.
- Seuil de poursuite ou d'arrêt décidé avant de voir les résultats, pas après.
- Bilan partagé tel quel au propriétaire : ce qui a marché, ce qui n'a rien donné, la suite proposée.

## Livrable

Enregistrements publiés + tests d'en-têtes datés.

## Journal

Consigner date, pays, boutique, action, lien ou URL, résultat mesuré et prochaine décision ; ne jamais réécrire un chiffre passé.

## Entrées à réunir avant de commencer

- Produit concerné, pays et langue visés, boutique officielle du pays (Whop, Chariow, Maketou, Gumroad ou Systeme.io).
- Prix exact affiché au checkout de cette boutique et devise, relevés le jour même.
- Objectif mesurable de l'action et période d'observation, écrits avant de commencer.
