# Facture / reçu / devis PDF FCFA — local, sans compte

Outil : `~/workspace/tools/ecommerce/ecom.py` (venv épinglé : reportlab, segno, phonenumbers).
Preuve 14 déc. 2026 : facture test 2 articles + livraison = 23 500 FCFA, PDF relu par extraction texte.

## Entrée
CSV ou JSON, colonnes exactes : `designation,quantite,prix_unitaire`.
Jamais de prix inventé : reprendre les prix confirmés par le vendeur.

## Commande
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py facture \
  --items articles.csv --vendeur "Nom boutique" --client "Nom client" \
  --numero F-2026-001 --date 2026-12-14 --type-doc Facture \
  --livraison 1000 --paiement "Mobile Money" \
  --numero-wa "+229 ..." --out facture.pdf
```
- `--type-doc` : Facture, Reçu ou Devis.
- `--tva` : 0 par défaut ; ne mettre 18 que si le vendeur est assujetti et le confirme.
- `--numero-wa` ajoute un QR wa.me avec message de paiement prérempli (numéro validé, format Bénin 01).
- Le total est calculé par l'outil, jamais saisi à la main.

## Contrôles avant envoi
1. Relire le PDF (extraction texte ou ouverture) : numéro, date, client, lignes, total.
2. Vérifier que le QR ouvre le bon numéro WhatsApp.
3. Nommer le fichier avec le numéro de document, archiver une copie.
4. Ne jamais modifier un PDF déjà envoyé : émettre un nouveau numéro.
5. Données client : ne mettre que ce qui est nécessaire, pas de pièce d'identité.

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
