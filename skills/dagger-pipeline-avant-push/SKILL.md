---
name: dagger-pipeline-avant-push
description: "Use when: écrire ou lancer un pipeline Dagger (build/test/lint) avant de pousser [chaîne] ou un site Next.js, ou porter ce pipeline en GitHub Actions. Not for: choisir un CI (choix-ci-cd-devops-gratuit-benin), YAML GitHub Actions seul, ni Dagger Cloud payant sans accord."
---

# Dagger — pipeline avant/après poussée

État local prouvé le 14 déc. 2026 : CLI **v0.21.12** (Apache-2.0, stable ;
la ligne 1.0 est en bêta, ne pas l'épingler sans raison) dans
`~/workspace/tools/cli-infra/dagger/dagger`, sha256 d'archive vérifié contre
le `checksums.txt` officiel dl.dagger.io. `dagger version` répond, mais
`dagger functions`/`dagger call` échouent ici : « start engine: driver for
scheme "image" was not available » — **aucun runtime conteneur**
(docker/podman/nerdctl absents, pas de daemon/privilèges sur cette VM).
Donc : écrire et relire le pipeline ici, l'exécuter là où un runtime existe
(runner GitHub Actions, machine de l'utilisateur avec Docker), jamais
prétendre un test local réussi. Dagger Cloud (Starter 20 $/mois, Scale
200 $/mois + usage CPU/mémoire/IO) : ne jamais souscrire sans accord
explicite ; le moteur open source suffit.

## Procédure

1. Vérifier le runtime d'abord : `which docker podman nerdctl` puis
   `docker info`. Absent → passer en mode « écrire + CI », le dire.
2. Module dans le repo cible (`.dagger/`, SDK TypeScript pour [chaîne]/Next.js,
   Python sinon) : fonctions petites et nommées `build`, `test`, `lint`,
   chacune sur image épinglée par digest ou tag précis (jamais `latest`),
   cache des dépendances (`node_modules`/`.next/cache`) via volume de cache
   Dagger, secrets uniquement en `Secret` (jamais en clair, jamais la clé
   Xingchi dans le repo : `.env.local` serveur seulement, hors pipeline).
3. Avant poussée (machine avec runtime) : `dagger functions` puis
   `dagger --progress plain call test` et `call build` ; corriger jusqu'au
   vert avant `git push`. C'est tout l'intérêt : même graphe en local et CI.
4. Après poussée : job GitHub Actions minimal qui installe la CLI épinglée
   v0.21.12 (archive officielle + checksum vérifié, jamais
   de script d'installation téléchargé et exécuté à l'aveugle) et lance les mêmes `dagger call`. Le runner fournit Docker.
5. Pour [boulangerie]/concours (Vercel) : Dagger sert de porte qualité
   (typecheck, tests, build) avant déploiement ; il ne remplace pas Vercel
   et ne publie rien tout seul. Aucun `publish`/push d'image sans accord.

## Pièges

- `--version` n'existe pas : c'est `dagger version`.
- Un pipeline qui passe en CI mais jamais lancé en local (ou l'inverse)
  casse la promesse : garder une seule définition.
- RAM ~7,8 Go ici : même avec un runtime, limiter la parallélisation des
  conteneurs de build Next.js.
- Ne pas confondre avec google/dagger (injection de dépendances Java).

## Exemple minimal (TypeScript, Next.js)

```typescript
// .dagger/src/index.ts — squelette à adapter au repo réel
import { dag, Container, Directory, object, func } from "@dagger.io/dagger"

@object()
class Ci {
  base(source: Directory): Container {
    return dag.container().from("node:24-bookworm-slim")
      .withDirectory("/src", source, { exclude: ["node_modules", ".next"] })
      .withWorkdir("/src")
      .withMountedCache("/root/.npm", dag.cacheVolume("npm"))
      .withExec(["npm", "ci"])
  }
  @func() async test(source: Directory): Promise<string> {
    return this.base(source).withExec(["npm", "test"]).stdout()
  }
  @func() async build(source: Directory): Promise<string> {
    return this.base(source).withExec(["npm", "run", "build"]).stdout()
  }
}
```

Vérifier les noms d'API contre la doc de la version épinglée avant usage :
les SDK bougent entre 0.21 et la bêta 1.0. Épingler aussi l'image Node par
digest dans un vrai pipeline, et exclure tout fichier de secrets du
contexte envoyé au moteur (`exclude` ci-dessus + `.gitignore` relu).

## Rapport à rendre

Version CLI, runtime utilisé (ou son absence prouvée), fonctions lancées,
résultat de chacune, durée, et ce qui reste non testé. Ne jamais écrire
« pipeline vert » si seule la CI l'a exécuté, ni l'inverse.
