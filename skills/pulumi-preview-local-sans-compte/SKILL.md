---
name: pulumi-preview-local-sans-compte
description: "Use when: prévisualiser ou déployer de l'infrastructure avec Pulumi en backend local/DIY sans compte Pulumi Cloud, stack dev/prod, secrets de stack. Not for: choisir IaC (choix-iac-devops-gratuit-pulumi-opentofu), Terraform/HCL, ni appliquer en prod sans accord explicite."
---

# Pulumi — preview d'abord, backend local sans compte

État local prouvé le 14 déc. 2026 : CLI **v3.280.0** (Apache-2.0) dans
`~/workspace/tools/cli-infra/pulumi/pulumi`, sha256 vérifié contre le
fichier checksums officiel get.pulumi.com. Mini-tâche réelle réussie sans
aucun compte : backend DIY `file://…/tests/pulumi-state`, projet YAML,
`stack init dev` → `preview` → `up --yes` → output relu, état JSON local
(`tests/pulumi-test.log`). Pulumi Cloud est optionnel (Free 1 utilisateur,
Essentials 40 $/mois, Pro 400 $/mois) : ne créer aucun compte ni carte sans
accord ; le backend DIY (fichier local, S3/GCS/Azure Blob/PostgreSQL)
suffit et garde l'état chez l'utilisateur.

## Procédure sûre

1. `export PULUMI_SKIP_UPDATE_CHECK=true` ; backend explicite :
   `pulumi login file://<dossier-état>` (jamais le backend par défaut en
   silence). L'état contient des secrets en clair possible : dossier hors
   repo public, jamais commité ([chaîne] est un repo public).
2. Une stack par environnement (`dev`, `prod`), config par stack
   (`pulumi config set`, `--secret` pour les secrets, passphrase
   `PULUMI_CONFIG_PASSPHRASE` hors chat/code).
3. **Toujours `pulumi preview` et montrer le diff avant `pulumi up`.**
   `up`/`destroy`/`refresh` sur une vraie infra (DOXAMI AWS/Turso/Supabase,
   domaine, base) exigent l'accord explicite de l'utilisateur sur le diff
   exact ; `destroy` est irréversible, jamais en routine.
4. Langage : TypeScript pour [chaîne]/Next.js, YAML pour un test sans runtime,
   Python sinon. Épingler les versions de providers dans le lockfile.
5. Après `up` : `pulumi stack output` (masquer les secrets), vérifier la
   ressource réelle (URL, santé), journaliser stack + version CLI.

## Pièges

- Preview ≠ garantie : un provider peut échouer à l'`up` (quotas, droits).
- Ne jamais éditer l'état JSON à la main ; `pulumi stack export/import`
  pour migrer de backend.
- Les déploiements hébergés Pulumi (Deployments/ESC/Neo) relèvent de
  Pulumi Cloud : hors périmètre gratuit local, ne pas les activer.
- Un `pulumi up` de test local sans ressource cloud (stack seule) prouve la
  chaîne, pas un déploiement réel : le dire honnêtement.

## Exemple minimal prouvé ici (YAML, sans cloud)

```yaml
name: test-local-[chaîne]
runtime: yaml
description: Mini-test local sans compte ni cloud
outputs:
  message:
    value: bonjour-depuis-pulumi-local
```

```bash
export PULUMI_SKIP_UPDATE_CHECK=true
export PULUMI_CONFIG_PASSPHRASE=<hors chat, hors code>
pulumi login file://<dossier-état-hors-repo>
pulumi stack init dev
pulumi preview          # lire le diff, le montrer
pulumi up --yes         # seulement après accord si infra réelle
pulumi stack output
```

Pour une vraie ressource, ajouter le provider épinglé (ex. un bucket ou un
enregistrement DNS) et relire le preview ligne par ligne : créations,
remplacements (destructifs) et suppressions doivent être expliqués en
français simple à l'utilisateur avant tout `up`.

## Rapport à rendre

Backend utilisé, stack, version CLI, diff du preview, résultat de l'`up`
ou raison de l'arrêt, outputs non secrets, et état de la ressource réelle
vérifié après coup. Dire explicitement si aucun compte cloud n'a été créé.
