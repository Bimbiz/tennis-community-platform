# Component Diagram (draft)

Editable source (Mermaid, rendered by GitHub). Updated in PA2: invitations and contact sharing (FR-45) added to the Matchmaking and Users and Auth modules.

```mermaid
flowchart LR
    subgraph APP["Mobile application (Flutter)"]
        PS["Player screens"]
        OS["Organizer screens"]
        ST["App state and logic"]
        LC["Local cache<br/>Drift (optional)"]
        PH["Push handler<br/>(planned)"]
        AC["API client<br/>generated from OpenAPI"]
        PS -- user actions --> ST
        OS -- user actions --> ST
        ST -- cached data --> LC
        ST -- calls the backend --> AC
        PH -- refreshes data --> ST
    end

    subgraph BE["Backend server (FastAPI, modular monolith)"]
        API["REST API<br/>routers, validation, JWT auth"]
        subgraph MOD["Domain modules"]
            TO["Tournaments"]
            MM["Matchmaking<br/>search, invitations,<br/>Swiss pairing, doubles pairs"]
            MR["Matches and Results<br/>confirmation, disputes,<br/>audit trail"]
            RA["Rating<br/>Glicko-2, Elo baseline"]
            UA["Users and Auth<br/>accounts, sessions,<br/>contact sharing"]
            NO["Notifications<br/>(planned)"]
            TO -- "requests pairs<br/>and pairings" --> MM
            TO -- "creates round<br/>matches" --> MR
            MM -- "reads ratings" --> RA
            MR -- "confirmed result:<br/>update ratings once" --> RA
            MM -- "shared contact after an<br/>accepted invitation (FR-45)" --> UA
            MM -- "invitations" --> NO
            MR -- "reminders, confirmation<br/>requests" --> NO
            UA -- "verification and<br/>reset emails" --> NO
        end
        DAL["Data access layer<br/>(ORM)"]
        API -- routes requests --> MOD
        MOD -- reads and writes data --> DAL
    end

    DB[("PostgreSQL")]
    PUSH["Push notification service<br/>FCM / APNs (planned)"]
    MAIL["Email service<br/>(planned)"]

    AC -- "REST/JSON over HTTPS" --> API
    DAL -- SQL --> DB
    NO -- push requests --> PUSH
    NO -- emails --> MAIL
    PUSH -. delivers notifications .-> PH
```

The diagram shows the main software components of the Amateur Tennis Community Platform and how they talk to each other. It zooms in on the two parts from the system context diagram, the mobile application and the backend server, and shows what each of them is made of.

The notation is kept simple: each box is a component and each arrow is an interaction, labelled with what it does where it is not obvious. The two large frames group the components of the mobile app and the backend. PostgreSQL is also part of our system, and the push and email services are external. Components marked "(planned)" are "could have" or "should have" features (see `docs/requirements/requirement-priorities-and-acceptance-criteria.md`) and aren't needed for the first version.

The technologies match the technology comparison (`docs/comparisons/technology-alternatives.md`): Flutter for the app, Drift for the optional local cache, FastAPI as a modular monolith for the backend, PostgreSQL for the database and Glicko-2 for ratings.

## Mobile application (Flutter)

- **Player screens.** Profile, opponent and partner search, tournament sign-up, result entry, result confirmation and dispute, rating and match history.
- **Organizer screens.** Tournament setup, registrations, generated doubles pairs and round pairings, schedule, dispute resolution and results.
- **App state and logic.** View models and the rules that run on the device. Both sets of screens go through it, so they never call the backend directly. The state management library isn't chosen yet.
- **Local cache** (planned). A Drift (SQLite) database holding tournaments, schedules and match history, so the app can show them without waiting for the network. It is a "could have" feature and never stores tokens or passwords.
- **API client.** A Dart client generated from the backend's OpenAPI description. This keeps the app in sync with the API without writing request code by hand. Session tokens are kept in the platform's secure storage (Keychain / Keystore), not in the local cache.
- **Push handler** (planned). Receives push notifications and tells the app to refresh the related data.

## Backend server (FastAPI, modular monolith)

- **REST API layer.** FastAPI routers, request validation with Pydantic, the generated OpenAPI description and JWT authentication with short-lived, revocable sessions. It is the only entry point to the backend and passes each request to the right module.
- **Users and Auth.** Accounts, privacy-notice consent, login and sign-out, account deletion, player profiles and the contact method a player agrees to share (FR-45).
- **Tournaments.** Tournament formats (singles or doubles), registrations and withdrawals, Swiss-style rounds, the schedule and standings.
- **Matchmaking.** The logic that matches players by rating: opponent and partner suggestions, invitations to play (FR-45), automatic doubles pairs and round pairings. It doesn't store ratings itself and reads them from the Rating module.
- **Matches and Results.** Submitting results, confirmation or dispute by the opponent, dispute resolution by the organizer, the audit trail of result changes, match history and statistics.
- **Rating.** Glicko-2 ratings, kept separately for singles and doubles, along with rating history and the NTRP-style level shown to players. Ratings change only when a result is confirmed or a dispute is resolved. Each confirmed match is processed as its own rating period, and the rating deviation grows with the time since a player's last match. A plain Elo implementation sits behind the same interface as a fallback and evaluation baseline.
- **Notifications** (planned). Turns events into push messages and emails: match reminders, result confirmation requests, account verification and password reset.
- **Data access layer.** ORM models and database migrations. The exact tool is still to be chosen.

The modules sit in one application and share one database. This is what lets a confirmed result and the rating update be saved in a single transaction.

## Data storage

- **PostgreSQL.** The main database: users, tournaments, registrations, matches, the result audit trail, ratings and rating history.
- **Local cache (Drift, planned).** The copy of data on the phone, described above.

## External services (planned)

- **Push Notification Service.** Firebase Cloud Messaging for Android and Apple Push Notification service for iOS.
- **Email Service.** A transactional email provider, used for account verification and password reset.

## Interactions

| From | To | What happens |
|---|---|---|
| Player screens, Organizer screens | App state and logic | User actions; the screens show the resulting state |
| App state and logic | Local cache | Reads and writes cached data |
| App state and logic | API client | Calls the backend |
| Push handler | App state and logic | Refreshes data when a notification arrives |
| API client | REST API layer | REST/JSON requests over HTTPS with a JWT token |
| REST API layer | Domain modules | Routes each request to the module that owns it |
| Tournaments | Matchmaking | Asks for doubles pairs and round pairings |
| Tournaments | Matches and Results | Creates the matches for each round |
| Matchmaking | Rating | Reads current ratings |
| Matchmaking | Users and Auth | Asks for the shared contact method after an invitation is accepted (FR-45) |
| Matchmaking | Notifications | New and answered invitations |
| Matches and Results | Rating | Sends confirmed or resolved results, which triggers the rating update |
| Matches and Results | Notifications | Match reminders and result confirmation requests |
| Users and Auth | Notifications | Verification and password-reset emails |
| Domain modules | Data access layer | Read and write data |
| Data access layer | PostgreSQL | SQL queries and transactions |
| Notifications | Push Notification Service | Push requests over HTTPS |
| Notifications | Email Service | Emails |
| Push Notification Service | Push handler | Delivers push notifications to the phone |

## Example: confirming a match result

1. The opponent taps "Confirm" on the Player screens. The request goes through App state and logic and the API client to the REST API layer.
2. The REST API layer checks the JWT token and its session, and passes the request to Matches and Results.
3. Matches and Results checks that the account belongs to the opposing side of the match, marks the result as confirmed and adds an entry to the audit trail. The Rating module recalculates the Glicko-2 ratings of everyone in the match. All of these changes are saved in one database transaction, and a repeated confirmation changes nothing.
4. The app reloads the updated rating (and stores it in the local cache, if the cache is implemented).

If the opponent taps "Dispute" instead, the result is marked as disputed and no rating changes. The organizer later resolves it, and the resolved score goes through step 3 in the same way. An organizer who played in the match can only mark it as void.

## Acceptance criteria check

| Criterion | Where it is covered |
|---|---|
| Mobile application component is shown | Mobile Application and its six components |
| Backend/API component is shown | Backend Server and its REST API layer |
| Database/storage component is shown | PostgreSQL, Data access layer and Local cache |
| Rating service/module is shown | Rating module |
| Matchmaking logic is represented | Matchmaking module, used by Tournaments and reading from Rating |
| Important external services are shown | Push Notification Service and Email Service, marked as planned |
| Component interactions are labelled | Every arrow has a label (see the table above) |
| Consistent with the selected technologies | Flutter, Drift, FastAPI modular monolith, PostgreSQL, Glicko-2 |
| Editable source and readable export | Editable source: the Mermaid block at the top of this file (added in PA2), rendered by GitHub. Export: `component-diagram.png`. `image-2.png` is the earlier export from October 2026. |

## Still open

This is a draft. It will change once these decisions are made:

- The Flutter state management library.
- The backend ORM and migration tool.
- Whether push notifications and the local cache are built in the first version.
- Hosting, which belongs in a deployment diagram rather than here.

## Files

- `component-diagram.png`: export of the current diagram; export it again after each edit.
- `image-2.png`: earlier exported image (October 2026), kept for history. The Mermaid block at the top of this file is the current, editable version.
