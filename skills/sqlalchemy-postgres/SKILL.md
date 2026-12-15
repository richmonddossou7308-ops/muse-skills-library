---
name: sqlalchemy-postgres
description: Expert guidance for SQLAlchemy 2.0 + Pydantic + PostgreSQL. Use when setting up database layers, defining models, creating migrations, or any database-related work.
---

# SQLAlchemy 2.0 + Pydantic + PostgreSQL Best Practices

Production-ready database layers. Source: cfircoo/claude-code-toolkit (MIT), text-only recovery 2026-12-11.

## Stack
- SQLAlchemy 2.0 with async support (asyncpg driver)
- Pydantic v2 for validation and serialization
- Alembic for migrations
- PostgreSQL only

## Core Principles
### 1. Separation of Concerns
```
models/       # SQLAlchemy ORM models (database layer)
schemas/      # Pydantic schemas (API layer)
repositories/ # Data access patterns
services/     # Business logic
```

### 2. Type Safety First
Always use SQLAlchemy 2.0 style with `Mapped[]` type annotations:
```python
from sqlalchemy.orm import Mapped, mapped_column
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
```

### 3. Async by Default
Use async engine and sessions for FastAPI:
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
engine = create_async_engine("postgresql+asyncpg://...")
```

### 4. Pydantic-SQLAlchemy Bridge
Keep models and schemas separate but mappable:
```python
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
```

### 5. Repository Pattern
Abstract database operations for testability and clean code.

## Intake / Routing
1. Setup database layer — initialize SQLAlchemy + Pydantic + Alembic from scratch
2. Define models — SQLAlchemy models with Pydantic schemas
3. Create migration — generate and manage Alembic migrations
4. Query patterns — async CRUD, joins, eager loading, optimization
5. Full implementation — complete database layer for a feature

Use this skill when the user mentions database, sqlalchemy, postgres, model, migration, alembic, repository, crud, query, async session, or connection pool. Do not use for non-PostgreSQL dialects or sync-only legacy 1.x codebases without noting the style difference.

## File Structure
```
src/
  db/base.py          # DeclarativeBase
  db/session.py       # Engine + async session factory
  db/dependencies.py  # FastAPI dependency
  models/user.py
  schemas/user.py
  repositories/base.py, user.py
  alembic/alembic.ini, env.py, versions/
```

## Essential Imports
```python
from sqlalchemy import String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from pydantic import BaseModel, ConfigDict, Field
```

## Connection String
PostgreSQL async URL form: `postgresql+asyncpg://user:pass@host:5432/dbname` — load credentials from environment/secret manager, never hardcode them.

## Success Criteria
Database layer is complete when:
- Async engine and session factory configured
- Base model with common fields (id, created_at, updated_at)
- Models use Mapped[] type annotations
- Pydantic schemas with from_attributes=True
- Alembic configured for async
- Repository pattern implemented
- FastAPI dependency for session injection
- Connection pooling configured for production
