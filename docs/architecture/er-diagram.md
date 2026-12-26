# ER Diagram

**Task:** ATC-46 (PA2)  
**Source format:** Mermaid (editable source below). Export: `er-diagram.png`.  
**Status:** target design for milestone 3. The proof of concept implements a part of it, see "Link to implementation".

## Purpose

Shows which data the system stores and how it is connected. It answers three questions: how singles and doubles fit into one model, how the database itself protects the rule "one result changes a rating once", and where personal data is kept.

```mermaid
erDiagram
    APP_USER ||--|| PROFILE : has
    APP_USER ||--o{ USER_SESSION : "signs in with"
    APP_USER ||--|{ RATING : "has, per discipline"
    APP_USER ||--o{ TOURNAMENT : organizes
    TOURNAMENT ||--o{ ENTRY : receives
    ENTRY ||--|{ ENTRY_MEMBER : "consists of"
    APP_USER ||--o{ ENTRY_MEMBER : "takes part as"
    TOURNAMENT ||--o{ MATCH : contains
    ENTRY ||--o{ MATCH : "plays as side 1 or 2"
    MATCH ||--o{ RESULT_EVENT : "is logged in"
    MATCH ||--o{ RATING_HISTORY : causes
    RATING ||--o{ RATING_HISTORY : "changes in"
    APP_USER ||--o{ INVITATION : "sends or receives"
    APP_USER ||--o{ PLAYER_BLOCK : "blocks or is blocked"

    APP_USER {
        int id PK
        string email UK "empty after deletion"
        string password_hash
        datetime email_verified_at
        datetime privacy_accepted_at
        datetime deleted_at
    }
    PROFILE {
        int user_id PK, FK
        string name
        string area
        float self_assessed_level
        string availability "optional"
        string contact_method "phone, telegram, none"
        string contact_value "hidden by default"
        point location "optional, never returned"
    }
    USER_SESSION {
        uuid id PK
        int user_id FK
        string refresh_token_hash
        datetime expires_at
        datetime revoked_at
    }
    RATING {
        int id PK
        int user_id FK
        string discipline "singles or doubles"
        float glicko_rating
        float glicko_rd
        float glicko_volatility
        float elo_rating
        int confirmed_matches
        datetime last_match_at
    }
    TOURNAMENT {
        int id PK
        int organizer_id FK
        string name
        string discipline "singles or doubles"
        date starts_on
        date ends_on
        datetime registration_closes_at
        string place
        string rules
        int rounds_planned
        string status
    }
    ENTRY {
        int id PK
        int tournament_id FK
        string origin "solo, premade, automatic"
        string status "invited, confirmed, withdrawn, removed"
    }
    ENTRY_MEMBER {
        int entry_id PK, FK
        int user_id PK, FK
        int tournament_id FK
    }
    MATCH {
        int id PK
        int tournament_id FK
        int round_no
        int entry1_id FK
        int entry2_id FK "empty for a bye"
        string court
        datetime scheduled_at
        string status
        string score
        int winner_entry_id FK
        int submitted_by FK
        bool rating_applied
    }
    RESULT_EVENT {
        int id PK
        int match_id FK
        int actor_id FK
        string action
        string old_status
        string new_status
        string detail
        datetime created_at
    }
    RATING_HISTORY {
        int id PK
        int rating_id FK
        int match_id FK
        float old_rating
        float new_rating
        float old_rd
        float new_rd
        float old_elo
        float new_elo
        datetime created_at
    }
    INVITATION {
        int id PK
        int from_user_id FK
        int to_user_id FK
        datetime proposed_from
        datetime proposed_to
        string message "up to 200 characters"
        string status "pending, accepted, declined, expired"
        datetime expires_at
    }
    PLAYER_BLOCK {
        int blocker_id PK, FK
        int blocked_id PK, FK
    }
```

## Elements

| Table | What it stores | Requirements |
|---|---|---|
| `app_user`, `user_session` | Account, consent to the privacy notice, revocable sessions | FR-16, FR-17, FR-34 to FR-37, NFR-19 |
| `profile` | Name, area, self-assessed level, contact and location settings | FR-12, FR-18, FR-33, FR-45, NFR-08 |
| `rating` | Current Glicko-2 and Elo values, one row for singles and one for doubles | FR-01, FR-02, FR-04 |
| `rating_history` | One row for each player and rating change | FR-40, FR-42 |
| `tournament` | Details and state of a tournament | FR-19 to FR-21, FR-39 |
| `entry`, `entry_member` | A side in a tournament: one player in singles, two in doubles | FR-22 to FR-24, FR-38 |
| `match` | Pairing, schedule, score and state | FR-25 to FR-30 |
| `result_event` | Who changed a result and when | FR-42 |
| `invitation`, `player_block` | Invitations to play | FR-45 |

## Rules kept by the database

| Rule | How |
|---|---|
| A player enters a tournament once, alone or in a team | Unique (`tournament_id`, `user_id`) in `entry_member`. This is why `tournament_id` is repeated there |
| One rating for each discipline | Unique (`user_id`, `discipline`) in `rating` |
| A match changes a rating at most once (FR-30, NFR-13) | Unique (`rating_id`, `match_id`) in `rating_history`, in addition to `rating_applied` and the row lock |
| A match has two different sides | Check `entry1_id <> entry2_id` |
| Nobody invites or blocks themselves | Check on both user columns |

"Two sides never meet twice" is checked by the pairing module, because the order of the sides in a match is not fixed.

## Personal data

Personal data is only in `app_user`, `profile`, `user_session` and the text of `invitation`. All other tables contain ids. When an account is deleted (FR-37), these columns are cleared and `deleted_at` is set. The row stays, so old matches and the ratings of other players do not change, and the app shows "Deleted player". `contact_value` is returned only to the other side of an accepted invitation, and `location` is used only to calculate a distance band (NFR-22).

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Columns `player1` and `player2` directly in the match | Works only for singles; doubles would need two more columns and special cases in pairing, results and standings |
| Separate tables for singles and doubles tournaments | The same logic twice |
| Only the rating history, with the current rating calculated each time | Every profile and pairing would read the whole history (NFR-01) |
| Standings as a table | They can be calculated from the matches; a copy could become wrong |

## Link to implementation

The proof of concept (`src/backend/app/models.py`, ATC-44) is a simplified version for singles:

| Target design | Proof of concept |
|---|---|
| `app_user`, `profile`, `rating` | One table `player` |
| `entry`, `entry_member` | One table `registration` |
| Sides of a match are entries | Sides are players |
| `tournament` with dates, place and rules | Name, number of rounds and status |
| Unique (`rating_id`, `match_id`) | Not added yet; protected by `rating_applied` |
| `user_session`, `invitation`, `player_block` | Not implemented |

The full schema with migrations is task E1 in sprint S1.
