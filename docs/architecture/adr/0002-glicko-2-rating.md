# ADR 0002: Glicko-2 with every match as its own rating period

**Status:** Accepted, October 2026 (algorithm). The parameters below are preliminary and are tuned in milestone 4  
**Drivers:** FR-02, FR-04, FR-30, FR-33, finding F15 (ratings become unreliable after a break)

## Context

Amateurs play rarely and with long breaks, and new players join all the time. The rating has to show how certain it is. Players want to see the result right after a match is confirmed, not at the end of a month.

## Options

| Option | For | Against |
|---|---|---|
| **Glicko-2** | Rating deviation (RD) shows uncertainty and grows during a break; the same value marks a level as "provisional" | More complex; designed for periods with several games per player |
| Elo | One number, easy to explain | The same step for a new and an experienced player; a break changes nothing |
| OpenSkill | Teams are supported directly | A Bayesian model that is harder to explain and tune in our time |

Options for the rating period: **every match** (the level changes at once, fits the confirmation transaction) or a fixed period such as a week or a tournament (closer to Glickman's recommendation of 10 to 15 games per period, but the player waits for the new level).

## Decision

Glicko-2, where every confirmed match is its own rating period. RD also grows with the time since the player's last match. Plain Elo is calculated next to it as the baseline for the evaluation and as the fallback.

| Parameter | Value in the proof of concept | Reason |
|---|---|---|
| Starting rating | 1500 for level 3.5, plus or minus 200 points per full level | Uses the self-assessed level (FR-33) |
| Starting RD, volatility | 350, 0.06 | Values from Glickman's paper for an unrated player |
| System constant tau | 0.5 | The value of the paper's example; the paper suggests 0.3 to 1.2 |
| Growth of RD in a break | One empty period per 30 days, at most 350 | Our assumption |
| Provisional level | RD above 110 | Our assumption |
| Elo K-factor | 32 | A common starting value |

## Consequences

- Good: the implementation gives the values of Glickman's example (1464.06, RD 151.52), test AT-02.
- Good: the level changes in the same transaction as the confirmation (ADR 0001).
- Bad: the first matches move the level strongly. After one match between two new players with level 3.5, the ratings are about 1662 and 1338, which is shown as levels 4.5 and 2.5. The "provisional" mark tells the player that this is not final. Whether the step is too big is checked in the simulation (task E15).
- Bad: one match per period is outside the recommended use of Glicko-2.

**Reconsider if:** in the simulation the ratings are unstable or predict worse than Elo. Then we use a longer period, or Elo.

**Links:** `src/backend/app/rating/`, `docs/comparisons/technology-alternatives.md` section 6, `docs/testing/verification-and-evaluation-plan.md` section 4
