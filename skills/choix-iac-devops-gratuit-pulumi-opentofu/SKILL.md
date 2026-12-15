---
name: choix-iac-devops-gratuit-pulumi-opentofu
description: "Use when: choosing free infrastructure-as-code (Pulumi vs OpenTofu vs Terraform/HCP) for a small project, or deciding whether IaC is needed at all versus a managed host. Not for: writing Pulumi code (pulumi) or Terraform modules (terraform-patterns, infrastructure-as-code)."
---

# Choisir son IaC gratuit : Pulumi, OpenTofu, Terraform… ou rien

Skill originale, licences et tarifs relus le 14 décembre 2026.
Revérifier le jour du choix : les paliers gratuits des couches
hébergées bougent, les licences des CLI beaucoup moins.

## Le point que tout le monde rate

L'outil IaC est presque toujours gratuit. **Ce qui se paie, c'est
la couche hébergée** : état (state) distant, runs, politiques,
historique — facturée par ressource gérée et par mois. Choisir un
IaC « gratuit », c'est donc choisir où vit le state et qui lance
les plans, pas seulement une syntaxe.

## Les faits (déc. 2026)

| Option | Licence CLI | Gratuit durable | Piège |
|---|---|---|---|
| OpenTofu | MPL 2.0 (Linux Foundation) | CLI gratuite, aucun plan payant du projet ; state chez toi (bucket chiffré) + ta CI | Tu fournis backend, verrouillage et sauvegardes |
| Pulumi | Apache 2.0 (moteur) | CLI gratuite, state local ou bucket possible ; Pulumi Cloud Free : 1 utilisateur, sans carte | Cloud payant dès l'équipe : Essentials 40 $/mois ; facturation par ressource |
| Terraform | BSL 1.1 depuis 1.6 (pas open source) | CLI utilisable gratuitement en usage interne ; HCP Terraform Free jusqu'à 500 ressources gérées | Au-delà : dès 0,10 $/ressource/mois ; gouvernance IBM/HashiCorp |
| Aucun IaC | — | Hébergeur managé (Vercel, Cloudflare, etc.) + config dans le dépôt | Plafond quand l'infra devient multi-services ou multi-cloud |

## Arbre de décision

1. Une seule app + une base, chez un hébergeur managé ? → **Pas
   d'IaC.** Un fichier de config versionné et des variables
   d'environnement suffisent ; l'IaC ajouterait un state à protéger
   sans rien automatiser de réel.
2. Infra réelle (plusieurs services, réseau, comptes cloud) et
   équipe qui vit en TypeScript/Python, tests unitaires souhaités
   sur l'infra ? → **Pulumi**, state dans un bucket que tu contrôles
   si le budget doit rester 0 ; Pulumi Cloud Free seulement en solo.
3. Préférence HCL déclaratif, modules existants, licence libre et
   neutralité fournisseur ? → **OpenTofu** + state chiffré +
   `plan` en CI gratuite (voir
   `choix-ci-cd-devops-gratuit-benin`), apply manuel ou approuvé.
4. Déjà investi dans HCP Terraform / besoin de ses runs hébergés ?
   → Terraform/HCP tant que tu restes sous 500 ressources ; noter
   le coût par ressource avant de dépasser, pas après la facture.

## Garde-fous

- Le state contient des secrets en clair : bucket privé, chiffré,
  versionné, jamais commité dans git, jamais partagé en capture.
- `plan`/`preview` relu par un humain avant tout `apply`/`up` qui
  touche la production ; destruction = confirmation explicite.
- Compter les ressources gérées avant de choisir un palier
  hébergé : 3 environnements × 200 ressources dépassent vite un
  « gratuit jusqu'à 500 ».
- Écrire le code : `pulumi`, `terraform-patterns`,
  `infrastructure-as-code`. Cette skill-ci ne fait que choisir.

## Migration sans drame

- Terraform → OpenTofu : le chemin le plus doux (même HCL, state
  compatible avec les versions récentes) ; tester `plan` à vide
  avant de basculer la CI.
- HCL → Pulumi : c'est une réécriture, pas une conversion ; ne la
  faire que si le langage généraliste apporte un gain réel
  (boucles, tests, composants partagés), jamais par mode.
- Dans tous les cas, exporter et sauvegarder le state avant la
  première commande du nouvel outil.

## Sortie attendue

Un verdict en une phrase (y compris « pas d'IaC pour l'instant »),
l'endroit où vivra le state, le coût mensuel à 0 / 100 / 500
ressources avec date de lecture, et le déclencheur qui ferait
revisiter le choix.
