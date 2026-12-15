---
name: github
description: Interact with GitHub using the gh CLI: create issues, open pull requests, check CI status, review PRs, manage releases, and run advanced queries with --json/--jq. Use for GitHub repositories, PRs, issues, code search, releases, or Actions runs.
---

# GitHub via the gh CLI

## When to use
- Issues, pull requests, reviews, releases, Actions runs, code search.
- Scripting GitHub operations with structured JSON output.
- Prefer `gh` over raw API calls: auth, pagination and formatting are handled.

## Free tier honesty
- GitHub Free: account required, no card; unlimited public/private repos,
  limited Actions minutes for private repos (public repos get free standard
  runner minutes), limited Packages storage. Team/Enterprise add branch
  protection rules, required reviewers, CODEOWNERS enforcement, more minutes.
  Verify current quotas on github.com/pricing before quoting numbers.
- Copilot and Codespaces are separate products with their own free tiers
  and limits; do not promise them as part of GitHub Free.
- Self-hosted alternatives: Forgejo/Gitea (lightweight) or GitLab CE.

## Auth
```bash
gh auth status
gh auth login        # interactive; token stored in system keyring/gh config
```
Never paste tokens into chat, scripts or commits; use `gh` auth or CI secrets.

## Core commands
```bash
gh repo view --json nameWithOwner,defaultBranchRef
gh issue list --state open --label bug --limit 20
gh issue create --title "..." --body-file issue.md
gh pr create --fill --draft
gh pr list --json number,title,author,reviewDecision
gh pr checks 123
gh pr view 123 --json title,body,files
gh run list --limit 10
gh run view <id> --log-failed
gh release create v1.2.0 --generate-notes
gh search code "TODO" --repo owner/repo
```

## JSON discipline
- Always request only needed fields: `--json number,title` plus
  `--jq '.[] | "\(.number) \(.title)"'` keeps output small and parseable.
- For API gaps: `gh api repos/{owner}/{repo}/... --jq ...` with the same
  auth; check rate limits with `gh api rate_limit` when scripting heavily.

## Workflow habits
- Check CI (`gh pr checks`) before requesting review or merging.
- Draft PRs for WIP; link issues with `Closes #123` in the PR body.
- Confirm before destructive actions: closing PRs/issues, deleting branches
  or releases, changing repo visibility or collaborators.

## Source
Condensed text-only recovery from TerminalSkills/skills skills/github (228 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.

## Actions and releases
- `gh workflow list`, `gh workflow run <name> -f key=value` to dispatch
  workflow_dispatch workflows manually.
- `gh run watch <id>` follows a run; `gh run rerun <id> --failed` retries
  only failed jobs.
- Releases: attach binaries with `gh release upload v1.2.0 dist/*`,
  edit notes with `gh release edit`, mark prereleases explicitly.
- Dependabot and security alerts: `gh api repos/{owner}/{repo}/dependabot/alerts`
  where the token has permission; treat findings as issues to triage.
- Projects: `gh project list`, `gh project item-list <n>` for board work.
