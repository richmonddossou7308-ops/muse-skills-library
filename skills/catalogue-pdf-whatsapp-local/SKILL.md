# Catalogue PDF WhatsApp — génération locale

Outil : `~/workspace/tools/ecommerce/ecom.py catalogue` (reportlab). Preuve 14 déc. 2026 : catalogue test 2 produits, liens wa.me par produit, PDF relu.

## Entrée
CSV/JSON : `nom,prix,description,image` (description et image optionnelles).
Prix FCFA exacts confirmés, vraies photos produits uniquement.

## Préparer les photos d'abord
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py image-produit photo.jpg --out photo.webp --taille 1080 --carre --fond-blanc
```
Fond propre : détourage rembg déjà installé (`~/workspace/tools/venv-image`, modèle u2netp, hors ligne), puis fond blanc carré.

## Commande
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py catalogue --produits produits.csv \
  --titre "Catalogue Boutique" --numero-wa "+229 ..." --out catalogue.pdf
```
Chaque produit porte un lien wa.me prérempli « je veux : nom (prix) ».

## Règles
1. Un catalogue = une date de prix ; régénérer dès qu'un prix change, ne pas corriger à la main.
2. Poids PDF léger pour WhatsApp : images 1080 px max, vérifier la taille du fichier.
3. Pas de stock inventé : retirer les produits en rupture ou l'indiquer si confirmé.
4. Relire le PDF page par page avant envoi (prix, photos, liens).
5. Le catalogue PDF complète le catalogue WhatsApp Business, il ne le remplace pas pour les commandes structurées.

## Dépannage
- Numéro WhatsApp refusé : vérifier le format international et le préfixe 01 béninois.
- PDF illisible ou prix faux : régénérer depuis le CSV corrigé, ne pas retoucher le PDF.
- Photo absente du catalogue : vérifier le chemin d'image dans le CSV.
- Total incohérent : contrôler quantités et prix unitaires dans le fichier source.
- Caractères accentués : fichier source en UTF-8, tester avec é/è/ç avant envoi massif.
## Bonnes pratiques
- Garder les CSV sources versionnés par date, ce sont eux la vérité.
- Tester sur un exemple étiqueté avant la première vraie commande.
- Archiver les PDF envoyés avec leur numéro de référence.
- Ne jamais mélanger données de test et données clients réelles.
- Vérifier la taille des fichiers avant envoi WhatsApp (connexion mobile).
## Limites honnêtes
- Outil local : pas d'envoi automatique, pas d'encaissement, pas de synchronisation stock.
- L'envoi WhatsApp et le paiement restent des gestes séparés et validés.
- Pour l'automatisation complète, voir la skill choix-plateforme-ecommerce-benin.
## Vérification finale avant livraison
- Le fichier produit s'ouvre et se relit sans erreur.
- Les montants FCFA correspondent aux prix confirmés par le vendeur.
- Le numéro WhatsApp est celui du vendeur, testé par un lien wa.me.
- Aucune donnée de test ne subsiste dans le document client.
- Le nom de fichier porte la référence et la date.
- Une copie est archivée avec le CSV source correspondant.
- Le client reçoit le fichier par le canal convenu, pas en masse.
- Tout écart est corrigé à la source puis régénéré.
- La preuve (commande, sortie, taille) est notée si le travail est journalisé.
- En cas de doute sur un prix ou un stock, demander avant d'envoyer.
## Historique et suivi
- Noter la date de génération et la version du fichier source.
- Conserver les anciennes versions hors du dossier d'envoi.
- Signaler au vendeur tout changement de prix ou de numéro.
- Refaire la preuve complète après toute mise à jour de l'outil.
- Ne pas écraser un document déjà transmis au client.
- Ranger les sorties par mois pour retrouver une commande.
- Supprimer les fichiers temporaires contenant des données clients.
- Garder ce mode d'emploi avec l'outil, pas seulement en mémoire.
