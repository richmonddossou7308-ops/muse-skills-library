---
name: docker-init
description: Generate production-ready docker-compose.yml and Dockerfile(s) by scanning project manifests and source for service dependencies (Postgres, MySQL, Redis, MongoDB, RabbitMQ, Kafka, Elasticsearch, MinIO, Mailhog), with healthchecks, security hardening and non-root Dockerfiles. Use when dockerizing or containerizing a project.
---

# Docker Init: dockerize a project by scanning it

## Guardrails
- Scan before generating: read `package.json`, `pyproject.toml`, `Gemfile`,
  `go.mod`, `Cargo.toml`, lockfiles, and search source for service usage
  (database URLs, Redis, queues, object storage, mail).
- If a Dockerfile/compose file already exists, read it fully and ask whether
  to update in place or regenerate; never silently overwrite.
- Only well-known official images with pinned tags; never invent image names.
- No secrets in generated files: `${VAR}` references plus a `.env.example`
  with placeholder names only.

## Detection map (examples)
- `pg` / `psycopg` / `DATABASE_URL=postgres...` -> `postgres:16-alpine`
- `mysql2` / `pymysql` -> `mysql:8` or MariaDB if the project uses it
- `redis` / `ioredis` / Celery broker -> `redis:7-alpine`
- `mongoose` / `pymongo` -> `mongo:7`
- `amqplib` / RabbitMQ URL -> `rabbitmq:3-management-alpine`
- S3 client with custom endpoint -> MinIO; SMTP in dev -> Mailhog/Mailpit

## Generated compose skeleton
```yaml
services:
  app:
    build: .
    ports: ["${APP_PORT:-3000}:3000"]
    env_file: [.env]
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_healthy
    restart: unless-stopped
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: ${DB_USER:-app}
      POSTGRES_PASSWORD: ${DB_PASSWORD:?set DB_PASSWORD in .env}
      POSTGRES_DB: ${DB_NAME:-app}
    volumes: [db-data:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER:-app}"]
      interval: 5s
      timeout: 3s
      retries: 10
  cache:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      retries: 10
volumes:
  db-data:
```

## Generated Dockerfile rules
- Multi-stage build matched to the detected stack; lockfile-faithful install
  (`npm ci`, `uv sync --frozen`, `bundle install --frozen`, `go mod download`).
- Non-root runtime user, `HEALTHCHECK` hitting a real health endpoint,
  exec-form CMD, `.dockerignore` generated alongside.

## Verify before handing over
```bash
docker compose config        # YAML + interpolation valid
docker compose build
docker compose up -d
docker compose ps            # all healthy
docker compose logs app      # no crash loop
```
Report exactly what was verified and what still needs the user's `.env` values.

## Free tier honesty
- Engine/Compose on Linux: free. Docker Desktop: free only for personal,
  non-commercial open source and small businesses under the employee/revenue
  thresholds; otherwise paid. Podman/nerdctl are free alternatives that run
  the same compose files in most cases.

## Source
Condensed text-only recovery from mgiovani/ai-arsenal skills/docker-init (173 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
