# ADR 0004: SQLAlchemy 2 with Alembic

**Status:** Proposed, December 2026. Used for the PA2 proof of concept and the midterm prototype; accepted or replaced before task E1 (database schema with migrations), because a later change would mean rewriting the models and queries  
**Drivers:** ADR 0001 (shared transaction), ADR 0003 (row locks), NFR-06, NFR-17

## Context

FastAPI has no ORM of its own. We need one that gives control over transactions and row locks, works with SQLite in tests, and has a tool for changing the schema without losing data.

## Options

| Option | For | Against |
|---|---|---|
| **SQLAlchemy 2 and Alembic** | Full control over transactions and `with_for_update`; typed models; Alembic compares the models with the database and drafts migrations | More to learn; separate classes for tables and for the API |
| SQLModel | One class for the table and the API; built on SQLAlchemy | An extra layer that hides details we need; API and database models should differ, for example an email must not be returned to other players (NFR-08) |
| Tortoise ORM | Simple, asynchronous | Smaller community and separate migration tool |
| SQL without an ORM | Full control | A lot of repeated code for a team of two |

## Decision

SQLAlchemy 2 with typed models and synchronous sessions, Pydantic classes for the API, Alembic for migrations. FastAPI runs synchronous handlers in a thread pool, which is enough for 30 concurrent users; we check this in the load test (AT-N01, AT-N02).

## Consequences

- Good: the lock is visible in the code: `session.get(Player, id, with_for_update=True)`.
- Good: queries are parameterised, which protects from SQL injection (NFR-06).
- Bad: fields are repeated in the table model and in the API model.
- To do: the proof of concept creates tables directly. Alembic is added in sprint S1 (task E1), before the first shared database.

**Links:** `src/backend/app/models.py`, `src/backend/app/db.py`
