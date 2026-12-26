# ADR 0003: PostgreSQL as the main database

**Status:** Accepted, October 2026 (recorded in December 2026)  
**Drivers:** FR-30, NFR-13, NFR-15 (restore from a backup), strongly connected data

## Context

Tournaments, entries, matches, results and ratings refer to each other. Two people can press "Confirm" at the same moment, or two matches of one player can be confirmed at once. The database has to protect the data in these cases.

## Options

| Option | For | Against |
|---|---|---|
| **PostgreSQL** | Transactions, foreign keys, row locks (`SELECT ... FOR UPDATE`); JSONB and PostGIS are available for later features | A bit more setup |
| MySQL | Also has transactions and row locks; common hosting | Fewer features that we may need later |
| MongoDB | Flexible documents | Our data is relational; consistency between documents would be our own work |
| SQLite only | No server | No row locks: writers wait for the whole database |

## Decision

PostgreSQL 16 for development in Docker, CI and the final deployment. SQLite is used only for fast local tests.

## Consequences

- Good: unique constraints and foreign keys stop duplicate entries and broken references even if the code has a mistake.
- Good: a standard backup with `pg_dump` covers NFR-15.
- Bad: SQLite and PostgreSQL behave differently under simultaneous requests, so tests for locks have to run on PostgreSQL.

**Links:** `../er-diagram.md`, `docs/comparisons/technology-alternatives.md` section 4
