# ADR 0006: Opponents inside a group of equal points

**Status:** Accepted by both members, December 2026. Reviewed after the simulation (task E15)  
**Drivers:** FR-25, the main goal of the project (even matches for amateurs), sources [22] and [23] of the literature review

## Context

FR-25 says that rounds pair players by points and then by rating, that nobody meets twice, and that a bye goes to the lowest player without one. It does not say who plays whom inside a group with equal points. The literature shows that this choice matters: in the simulations of Sauer, Cseh and Lenzner [23] it had a major effect on the accuracy of the final ranking.

## Options

Example for eight players with equal points, ordered by rating:

| Option | Pairs | For | Against |
|---|---|---|---|
| **Neighbours (Monrad)** | 1-2, 3-4, 5-6, 7-8 | The most even matches | The least accurate final ranking in [23] |
| Upper half against lower half (Dutch) | 1-5, 2-6, 3-7, 4-8 | Common in chess; more accurate ranking | Less even matches |
| Strongest against weakest (Burstein) | 1-8, 2-7, 3-6, 4-5 | The most accurate ranking in [23] | The most uneven matches in the first round |

## Decision

The prototype uses neighbours, because an amateur wants an interesting match more than an exact place in the table. The three options are compared in our own simulation with 7 to 12 players by two measures: accuracy of the final ranking and expected closeness of the matches. If another option is clearly better for our event size, a new record replaces this one.

## Consequences

- Good: simple rule that is easy to explain to players.
- Bad: the final table is less exact. Points are compared first, so the rating only decides ties.
- The results of [23] are for chess and mostly for 32 players, so they cannot be moved directly to our small events.

**Links:** `docs/literature-review/search-method-and-swiss-system.md`, `docs/requirements/functional-requirements-addition.md` (FR-25)
