# QR paiement / WhatsApp + codes-barres — local

Outils : `~/workspace/tools/ecommerce/ecom.py qr|wa-link|barcode` (segno, phonenumbers, python-barcode, épinglés).
Preuves 14 déc. 2026 : QR wa.me 264×264, EAN-13 3012345678902 avec clé de contrôle calculée.

## Lien WhatsApp prérempli
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py wa-link "+229 01 ..." --message "Bonjour, je veux commander."
```
Le numéro est validé (phonenumbers, région BJ, nouveau format 01) ; un numéro invalide est refusé.

## QR code
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py qr --numero "+229 01 ..." --message "Bonjour" --out qr.png
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py qr --data "texte ou URL de paiement fourni" --out qr-paiement.png
```
- Un QR de paiement ne contient que ce que le prestataire fournit (URL/texte officiel) : ne jamais fabriquer un format de paiement Mobile Money.
- Tester le QR avec un téléphone avant impression/partage.
- Contraste noir sur blanc, marge de silence conservée, taille d'impression ≥ 3 cm.

## Code-barres
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py barcode 301234567890 --type ean13 --out ean.png
```
EAN-13 : 12 chiffres fournis, la 13e clé est calculée. Un vrai code EAN commercial exige un préfixe GS1 acheté ; en interne, préférer Code128 avec le SKU maison.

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
