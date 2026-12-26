# ADR 0001: Backend as a modular monolith

**Status:** Accepted, October 2026 (recorded in December 2026)  
**Drivers:** FR-30 and NFR-13 (a result changes ratings exactly once, with no partial update), NFR-02 (confirmation and rating update within 3 seconds), two developers

## Context

Confirming a result has to do several things together: change the match status, update the ratings of all players, save the rating history and write the audit trail. If only a part of this is saved, the ratings become wrong and are hard to repair. The backend has one developer, and the whole team is two people.

## Options

| Option | For | Against |
|---|---|---|
| **Modular monolith** | One database transaction covers the result and the ratings; one application to run and test; clear modules | Module boundaries are kept by discipline and code review, not by the network |
| Microservices | Services can be scaled and deployed separately | The confirmation and the rating update are in different databases, so extra patterns (saga, outbox) are needed; too much work for two people |
| Layered monolith | Simplest start | Code of different features gets mixed, so the rating logic is hard to test and replace separately |

## Decision

One FastAPI application with a module for each area: users and auth, tournaments, matchmaking, matches and results, rating, notifications. The rating module gets the match and the open transaction and never commits by itself; the caller commits everything together.

## Consequences

- Good: "exactly once" is achieved with a normal transaction and a row lock. In the proof of concept, a failed transaction leaves no partial update (test AT-N13).
- Good: the rating module can be tested alone and replaced by Elo without changing other modules.
- Bad: the whole backend is deployed and restarted together. This is acceptable for 30 concurrent users (NFR-01).
- Bad: nothing technical stops one module from using the tables of another. We check this in pull requests.

**Reconsider if:** one module needs its own scaling, or the team grows.

**Links:** `../Component Diagram.md`, `../sequence-diagram.md`, `docs/comparisons/technology-alternatives.md` section 3
