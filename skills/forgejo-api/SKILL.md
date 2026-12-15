---
name: forgejo-api
description: Interact with Forgejo and Gitea REST APIs: create repos, manage issues and PRs, administer users and orgs, search, releases and workflows. Use for Forgejo, Gitea, or self-hosted git alternatives to GitHub/GitLab.
---

# Forgejo / Gitea API

## Why Forgejo/Gitea
- Free, open-source, self-hosted git forge: repos, issues, PRs, releases,
  Actions-compatible CI, wiki. Runs on a small VPS or even a Raspberry Pi.
- No account with a vendor, no per-seat pricing; you control the data.
- Forgejo is a community fork of Gitea; their REST APIs are largely compatible
  (`/api/v1/...`), so most patterns below work on both.

## Authentication
- Create a personal access token in Settings > Applications, with only the
  scopes needed (e.g. `write:repository`, `write:issue`).
- Send it as `Authorization: token $TOKEN` (portable across Forgejo and
  Gitea; Forgejo also accepts `Bearer`).
- Never commit the token; read it from an environment variable or secret store.

## Canonical call pattern
```bash
# List your repositories
curl -s -H "Authorization: token $FORGEJO_TOKEN" \
  "$FORGEJO_URL/api/v1/user/repos?limit=50"
# Create a repository
curl -s -X POST -H "Authorization: token $FORGEJO_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"name":"my-project","private":true,"auto_init":true}' \
  "$FORGEJO_URL/api/v1/user/repos"
# Create an issue
curl -s -X POST -H "Authorization: token $FORGEJO_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"title":"Bug report","body":"Steps to reproduce..."}' \
  "$FORGEJO_URL/api/v1/repos/$OWNER/$REPO/issues"
```

## Operations map
- Repos: `POST /user/repos`, `GET /repos/{owner}/{repo}`, branches, contents,
  commits, branch protection under `/repos/{owner}/{repo}/branch_protections`.
- Issues: list with `?type=issues&state=open` (without `type`, PRs are mixed in),
  comments, labels, milestones.
- PRs: `POST /repos/{owner}/{repo}/pulls`, reviews, merge with
  `POST .../pulls/{index}/merge`.
- Releases: `POST /repos/{owner}/{repo}/releases`, attach assets.
- Orgs/teams: `/orgs/{org}/teams`, membership and repo permissions.
- Search: `/repos/search?q=...`, `/users/search?q=...`.

## Pagination and errors
- `page` + `limit` query params; the `Link` response header tells you if
  there is a next page. Always check the HTTP status before parsing JSON.
- 401 = bad/expired token, 403 = scope or permission, 404 = wrong owner/repo
  or private repo without access, 422 = validation (name already taken).

## Self-hosting sketch
- Single binary or Docker image `codeberg.org/forgejo/forgejo` (pin a major
  version tag; there is no `latest` tag). SQLite is fine for small instances,
  PostgreSQL for larger ones.
- Put it behind HTTPS (reverse proxy), back up the data volume and database,
  and disable open registration if it is a private instance.
- Forgejo Actions runs workflows from `.forgejo/workflows/` first, then
  `.gitea/workflows/`, then `.github/workflows/` as fallback; runners are
  self-hosted, so CI minutes cost only your own compute.

## Source
Condensed text-only recovery from petejm/forgejo-cli skills/forgejo-api (396 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
