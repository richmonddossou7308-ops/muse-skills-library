---
name: docker-helper
description: Build, debug, and optimize Docker configurations: create Dockerfiles, fix build errors, optimize image size, write docker-compose files, debug container issues, set up multi-stage builds, healthchecks, networks and volumes.
---

# Docker Helper

## When to use
- Writing/fixing a Dockerfile or compose.yaml, shrinking images.
- Debugging containers that restart, fail healthchecks, or cannot reach
  each other / volumes / DNS.
- Multi-stage builds, BuildKit cache, non-root users, registry pushes.

## Free tier honesty
- Docker Engine and Compose on Linux are free and open source.
- Docker Desktop is free for personal use, non-commercial open source, and
  small businesses (fewer than 250 employees AND under 10M USD annual
  revenue); larger commercial use and government entities need a paid
  subscription. Verify current terms on docker.com/pricing.
- Free alternatives with no company-size test: Podman (+ Podman Desktop),
  nerdctl/containerd, Colima on macOS. Docker Hub free accounts have pull
  rate limits; anonymous pulls are limited more.

## Dockerfile rules
- Pin base image versions (`node:20-alpine`, not `latest`); prefer slim/alpine
  or distroless for runtime, full images only in build stages.
- Multi-stage: build deps never ship in the runtime image.
- Copy dependency manifests and install before copying source (layer cache).
- Run as a non-root `USER`; handle SIGTERM (exec-form CMD, tini if needed).
- No secrets in layers or build args; use BuildKit secret mounts.
- Add a `.dockerignore` (node_modules, .git, build output, env files).

```dockerfile
# syntax=docker/dockerfile:1
FROM node:20-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
FROM node:20-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY --from=deps /app/node_modules ./node_modules
COPY . .
USER node
EXPOSE 3000
HEALTHCHECK CMD wget -qO- http://localhost:3000/health || exit 1
CMD ["node", "server.js"]
```

## Compose rules
```yaml
services:
  app:
    build: .
    ports: ["3000:3000"]
    environment:
      DATABASE_URL: postgres://app:${DB_PASSWORD}@db:5432/app
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped
  db:
    image: postgres:16-alpine
    volumes: [db-data:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      retries: 10
volumes:
  db-data:
```
- Validate with `docker compose config` before `up`.
- Secrets via `.env` (not committed) or compose secrets; never literal passwords.
- Named volumes for data, bind mounts for dev code; know which you are using
  before deleting anything. `docker compose down -v` destroys volumes.

## Debugging
```bash
docker compose ps
docker compose logs -f app
docker inspect <container> --format '{{json .State}}'
docker exec -it <container> sh
docker system df
```
- Restarting loop: read logs first, check exit code and healthcheck command.
- DNS between services uses service names on the compose network, not localhost.
- Disk full: `docker system df`, prune images/build cache deliberately;
  never prune volumes without explicit confirmation.

## Source
Condensed text-only recovery from TerminalSkills/skills skills/docker-helper (229 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
