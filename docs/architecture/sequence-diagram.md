# Sequence Diagram: Result Confirmation and Rating Update

**Task:** ATC-46 (PA2)  
**Source format:** Mermaid (editable source below). Export: `sequence-confirm-result.png`.

## Purpose

Shows the most important scenario of the system: the opponent confirms a score and both ratings change exactly once (UC-10, UC-15, FR-28, FR-30, NFR-13). It also shows what happens if the request comes twice.

```mermaid
sequenceDiagram
    autonumber
    actor O as Opponent
    participant A as Mobile app
    participant M as Matches and Results
    participant R as Rating
    participant D as PostgreSQL

    O->>A: taps "Confirm"
    A->>M: POST /matches/{id}/confirm
    M->>D: begin, read the match FOR UPDATE
    D-->>M: match, row locked

    alt not the opponent of the submitter
        M-->>A: 403 Forbidden
    else match is not pending (for example a repeated request)
        M-->>A: 409 Conflict, nothing changes
    else match is pending
        M->>M: status = confirmed
        M->>R: apply_result(match)
        R->>D: read both players FOR UPDATE, in id order
        D-->>R: ratings before the match
        R->>R: calculate Glicko-2 and Elo
        R->>D: new ratings, two history rows, rating_applied = true
        R-->>M: applied
        M->>D: add result event, commit
        D-->>M: saved, locks released
        M-->>A: 200, confirmed match
        A->>M: GET player profiles
        M-->>A: new levels
        A-->>O: result and new level
    end
```

## Elements

| Step | Why it is there |
|---|---|
| Lock on the match | Two simultaneous confirmations wait for each other. The second one sees the status "confirmed" and gets 409 |
| Check of the role | Only the opponent of the submitter may confirm (FR-28); the organizer may not do it for a player (FR-41) |
| Lock on the players in id order | Two matches of the same player are calculated one after the other. The fixed order prevents a deadlock |
| Ratings before the match | Both new ratings are calculated from the old values, so the order of the players does not matter |
| One commit | If anything fails before it, nothing is saved (NFR-13) |

**Dispute.** If the opponent taps "Dispute", the status becomes disputed and the Rating module is not called. When the organizer enters a corrected score, the same steps run with the status "resolved". For a void match the Rating module is not called.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Update ratings in a background job after the confirmation | The player would see an old level, and a failed job would leave a confirmed match without a rating change |
| Only the flag `rating_applied`, without a lock | Two requests can both read "not applied" before one of them saves |
| Serializable isolation level for the whole database | Also correct, but every conflict becomes an error that the code has to repeat |

## Link to implementation

The Rating part (`apply_result` in `src/backend/app/rating/service.py`) is the proof of concept of PA2, with the tests AT-30 and AT-N13. The endpoint and the lock on the match belong to the backend for the midterm review (ATC-52). Sign-in with a token is left out of the diagram; it is added in milestone 3.
