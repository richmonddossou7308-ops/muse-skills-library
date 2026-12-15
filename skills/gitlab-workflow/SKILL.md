---
name: gitlab-workflow
description: GitLab best practices for merge requests, CI/CD pipelines, issue tracking, and DevOps workflows. Use when working with GitLab projects, merge requests, .gitlab-ci.yml, environments, or the glab CLI.
---

# GitLab Workflow

## When to use
- Merge requests, code review, protected branches on GitLab (SaaS or self-hosted).
- Writing or debugging `.gitlab-ci.yml`: stages, jobs, rules, cache, artifacts.
- Issues, boards, milestones, environments and deployments.
- Driving GitLab from the terminal with the `glab` CLI.

## Free tier honesty
- GitLab.com Free: account required, no card; limited CI/CD compute minutes
  per month for private projects and feature limits vs Premium/Ultimate.
  Verify current quotas on gitlab.com/pricing before quoting numbers.
- Self-hosted GitLab Community Edition is free and open source; you pay only
  for your server. It needs noticeably more RAM than Forgejo/Gitea.
- `glab auth login` stores a token locally; create a personal access token
  with the narrowest scopes (`api` only when needed).

## glab essentials
```bash
glab auth status
glab mr create --fill --target-branch main
glab mr list --state opened
glab ci status          # pipeline status for current branch
glab ci trace <job>     # logs of a failing job
glab ci retry <job>     # retry flaky jobs only
glab issue create --title "..." --label bug
```
Verify the remote really is GitLab first: `git remote -v | grep -i gitlab`.

## CI/CD skeleton
```yaml
stages: [test, build, deploy]
default:
  image: node:20
  cache:
    key:
      files: [package-lock.json]
    paths: [node_modules/]
test:
  stage: test
  script:
    - npm ci
    - npm test
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
deploy:
  stage: deploy
  environment: production
  when: manual
  script: [./deploy.sh]
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

## Merge request practice
- Draft MRs for work in progress: `glab mr create --draft`, mark ready later.
- Reference issues explicitly: `Closes #123` auto-closes, `Relates to #123` links.
- Check CI before requesting review; fix red pipelines before pinging reviewers.
- Protected branches: require MR, approvals and passing pipeline to merge.

## Debugging pipelines
- `glab ci trace` first; the log usually names the failing command.
- Validate YAML with the CI Lint tool (Project > CI/CD > Pipelines > CI Lint)
  or `glab ci lint` where available.
- Docker-in-Docker needs the `docker:dind` service and privileged runners on
  self-hosted; prefer building with Kaniko/Buildah when privileged is unavailable.

## Source
Condensed text-only recovery from Mindrally/skills gitlab-workflow (353 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
