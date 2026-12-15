---
name: bitbucket-workflow
description: Bitbucket best practices for pull requests, Pipelines CI/CD, Jira integration, and Atlassian ecosystem workflows. Use when structuring Bitbucket PRs, Gitflow branching, Jira smart commits, or deployment environments.
---

# Bitbucket Workflow Best Practices

## Pull requests
- One feature or fix per PR; title references the Jira issue, e.g.
  `PROJ-123: Add user authentication`.
- Description template: Summary, Changes, Testing, checklist (tests pass,
  docs updated, no secrets committed).
- Small PRs get reviewed faster; split refactors from behaviour changes.

## Branching (Gitflow)
- `main` = production, `develop` = integration, `feature/*`, `release/*`,
  `hotfix/*` short-lived.
- Branch names carry the issue key: `feature/PROJ-123-user-auth`.
- Protect `main` and `develop`: no direct pushes, PR + approvals required.

## Pipelines per branch
```yaml
image: node:20
definitions:
  caches:
    npm: ~/.npm
  steps:
    - step: &build
        name: Build and test
        caches: [npm]
        script:
          - npm ci
          - npm test
pipelines:
  branches:
    develop:
      - step: *build
      - step:
          name: Deploy staging
          deployment: staging
          script: [./deploy.sh staging]
    main:
      - step: *build
      - step:
          name: Deploy production
          deployment: production
          trigger: manual
          script: [./deploy.sh production]
  pull-requests:
    '**':
      - step: *build
```

## Jira integration
- Smart commits: `PROJ-123 #comment Fixed login redirect`,
  `PROJ-123 #time 2h`, `PROJ-123 #done`.
- Automation rules can move the issue to In Progress on branch creation and
  to In Review when a PR opens (Jira project automation).
- Link commits, branches and PRs to the issue so the Development panel is useful.

## Deployments
- Define staging/production environments; per-environment secured variables
  hold deploy keys, never plain repository variables for production secrets.
- Manual trigger for production, automatic for staging.
- Record deployments so rollbacks know which commit is live where.

## Free tier honesty
- Free Bitbucket Cloud plan: small-team user cap and limited monthly build
  minutes; Atlassian account required, no card for free. Verify current
  numbers on Atlassian pricing before quoting them.
- Jira integration needs a Jira site; its free plan also has a user cap.

## Checklist before merge
- Pipeline green on the PR, approvals met, no merge conflicts.
- Jira issue updated via smart commit or manually.
- Changelog/release notes updated if user-facing.

## Source
Condensed text-only recovery from Mindrally/skills bitbucket-workflow (421 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
