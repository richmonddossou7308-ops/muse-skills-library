---
name: bitbucket
description: Manage repositories, pipelines, and code review with Bitbucket Cloud. Use when setting up Bitbucket repositories, configuring Bitbucket Pipelines CI/CD, managing pull requests, branch permissions, or using the Bitbucket REST API.
---

# Bitbucket Cloud

## When to use
- Create or configure a Bitbucket Cloud repository, workspace or project.
- Write or debug `bitbucket-pipelines.yml`, Pipes, caches, artifacts, deployments.
- Open, review or merge pull requests; set branch permissions and required approvals.
- Query the Bitbucket REST API 2.0 (workspaces, repos, PRs, pipelines).

## Free tier honesty
- Bitbucket Cloud has a free plan for small teams (user cap applies, currently
  5 users) with limited Pipelines build minutes per month; check the current
  Atlassian pricing page before promising limits, they change.
- A free Atlassian account is required. No card is needed for the free plan.
- API access uses an app password or API token created in account settings;
  never commit it, pass it via environment variables or CI secured variables.

## Pipelines basics
```yaml
image: node:20
definitions:
  caches:
    node: ~/.npm
pipelines:
  default:
    - step:
        name: Build and test
        caches: [node]
        script:
          - npm ci
          - npm run build
          - npm test
        artifacts:
          - dist/**
  branches:
    main:
      - step:
          name: Deploy
          deployment: production
          trigger: manual
          script:
            - ./deploy.sh
```

## Key concepts
- Steps run in Docker containers; pin the image tag, do not use `latest`.
- `size: 2x` doubles memory/CPU but consumes build minutes faster.
- Parallel steps: wrap steps in `- parallel:` for independent test suites.
- Services (postgres, redis) are declared under `definitions.services` and
  referenced per step; they are reachable on localhost.
- Pipes are reusable components, e.g. `atlassian/aws-s3-deploy:1.1.0`; pin
  versions and pass secrets as secured repository/deployment variables.
- Variables: repository variables, deployment variables per environment, and
  built-ins such as `$BITBUCKET_COMMIT`, `$BITBUCKET_BRANCH`, `$BITBUCKET_REPO_SLUG`.

## Pull requests and branch permissions
- Require a minimum number of approvals and successful builds before merge
  (Repository settings > Branch permissions).
- Use default reviewers so the right people are added automatically.
- Keep PRs small, link the Jira issue key in branch name and PR title.

## REST API pattern
```bash
# List repositories in a workspace (token from environment, never hardcoded)
curl -s -u "$BB_USER:$BB_APP_PASSWORD" \
  "https://api.bitbucket.org/2.0/repositories/$WORKSPACE?pagelen=50"
# Trigger a pipeline on a branch
curl -s -X POST -u "$BB_USER:$BB_APP_PASSWORD" \
  -H 'Content-Type: application/json' \
  -d '{"target":{"type":"pipeline_ref_target","ref_type":"branch","ref_name":"main"}}' \
  "https://api.bitbucket.org/2.0/repositories/$WORKSPACE/$REPO/pipelines/"
```

## Debugging
- Read the failing step log first; most failures are cache, image or variable issues.
- Validate YAML locally before pushing; a syntax error fails the whole pipeline.
- Check build-minute consumption in workspace settings if pipelines stop starting.
- Reproduce locally with the same Docker image: `docker run -it node:20 bash`.

## Source
Condensed text-only recovery from TerminalSkills/skills skills/bitbucket (293 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
