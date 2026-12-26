# Architecture Decision Records

**Task:** ATC-45 (PA2)  
Each record describes one decision: context, options, decision and consequences. A record is never deleted; if a decision changes, a new record replaces it and the old one gets the status Superseded.

| No. | Decision | Status |
|---|---|---|
| [0001](0001-modular-monolith.md) | Backend as a modular monolith | Accepted, October 2026 |
| [0002](0002-glicko-2-rating.md) | Glicko-2 with every match as its own rating period | Accepted, October 2026; parameters are preliminary |
| [0003](0003-postgresql.md) | PostgreSQL as the main database | Accepted, October 2026 |
| [0004](0004-sqlalchemy-and-alembic.md) | SQLAlchemy 2 with Alembic | Proposed, used in the proof of concept and the midterm prototype |
| [0005](0005-hosting-in-kazakhstan.md) | Hosting on one server in Kazakhstan | Proposed, the provider is not chosen |
| [0006](0006-swiss-pairing-rule.md) | Opponents inside a group of equal points | Accepted, December 2026; reviewed after the simulation |

**Still open:** the Flutter state management library (owner: Timur, sprint S1).

**Statuses:** Proposed (written down, not yet agreed by both members), Accepted, Superseded.
