# Use Case Diagram

Editable source (Mermaid, rendered by GitHub; edit here or at https://mermaid.live). Updated in PA2: UC-23 added after the supervisor's feedback.

```mermaid
flowchart LR
    Guest(["Guest"])
    RU(["Registered user"])
    Player(["Player"])
    Org(["Tournament organizer"])
    Player -. is a .-> RU
    Org -. is a .-> RU

    subgraph SYS["Amateur Tennis Community Platform"]
        UC01(["UC-01 Register account"])
        UC02(["UC-02 Log in"])
        UC03(["UC-03 Manage profile and contact sharing"])
        UC04(["UC-04 Browse tournaments"])
        UC05(["UC-05 View schedules, draws and results"])
        UC06(["UC-06 Find opponent or partner"])
        UC23(["UC-23 Invite to play and share contact"])
        UC07(["UC-07 Register for tournament"])
        UC08(["UC-08 Register as a team with a partner"])
        UC09(["UC-09 Submit match result"])
        UC10(["UC-10 Confirm match result"])
        UC11(["UC-11 Dispute match result"])
        UC12(["UC-12 View rating and level"])
        UC13(["UC-13 View statistics and match history"])
        UC14(["UC-14 Match players by rating (system)"])
        UC15(["UC-15 Update player ratings (system)"])
        UC16(["UC-16 Create tournament"])
        UC17(["UC-17 Manage registrations"])
        UC18(["UC-18 Form doubles pairs automatically"])
        UC19(["UC-19 Generate round pairings"])
        UC20(["UC-20 Schedule matches"])
        UC21(["UC-21 Resolve disputed result"])
        UC22(["UC-22 Publish final standings"])
    end

    Guest --- UC01
    RU --- UC02
    RU --- UC03
    RU --- UC04
    RU --- UC05
    Player --- UC06
    Player --- UC23
    Player --- UC07
    Player --- UC09
    Player --- UC10
    Player --- UC12
    Player --- UC13
    Org --- UC16
    Org --- UC17
    Org --- UC18
    Org --- UC19
    Org --- UC20
    Org --- UC21
    Org --- UC22

    UC06 -. include .-> UC14
    UC23 -. extend .-> UC06
    UC08 -. extend .-> UC07
    UC11 -. extend .-> UC10
    UC10 -. include .-> UC15
    UC21 -. include .-> UC15
    UC18 -. include .-> UC14
    UC19 -. include .-> UC14
```

The diagram shows what people can do with the Amateur Tennis Community Platform. The rectangle is the system, the ovals inside it are use cases, and the stick figures outside are the actors.

## Actors

- **Guest.** Someone without an account. The only thing they can do is register.
- **Registered User.** Anyone who has an account. Player and Tournament Organizer both inherit from it (the hollow-arrow lines), so everything a Registered User can do is also available to both of them. One person can be a player and an organizer at the same time.
- **Player.** An amateur player who looks for opponents and partners, registers for tournaments, reports and confirms results and follows their rating.
- **Tournament Organizer.** Someone who creates and runs tournaments for a club or community.

Notifications and admin functions are not shown. Push notifications are a "could have" feature, and there is no admin role in the current scope.

## Use cases

The two use cases drawn with a white fill (UC-14 and UC-15, see the legend) are done automatically by the system. They have no actor of their own and are reached only through «include» from other use cases.

| ID | Use case | Actor | Relationship | What it means |
|---|---|---|---|---|
| UC-01 | Register account | Guest | | Create an account with email and password, enter name, area and self-assessed level, and accept the privacy notice |
| UC-02 | Log in | Registered User | | Sign in to the app and sign out |
| UC-03 | Manage profile | Registered User | | Edit name, area, contact details and self-assessed starting level; delete the account |
| UC-04 | Browse tournaments | Registered User | | See upcoming and running tournaments |
| UC-05 | View schedules, draws and results | Registered User | | See match times, draws and results of a tournament |
| UC-06 | Find opponent or partner | Player | includes UC-14 | Get suggestions for players at a similar level, send an invitation to play and, after it is accepted, see the contact method the other player shares (FR-45) |
| UC-07 | Register for tournament | Player | | Sign up for a singles or doubles tournament; withdraw before registration closes |
| UC-08 | Register as a team with a partner | Player | extends UC-07 | While signing up for a doubles tournament, invite a chosen partner. The team is registered only after the invited partner (also a Player) accepts. |
| UC-09 | Submit match result | Player | | Enter the score of a tournament match the player played |
| UC-10 | Confirm match result | Player | includes UC-15 | The opponent confirms the submitted score, which triggers the rating update |
| UC-11 | Dispute match result | Player | | The opponent rejects the submitted score. The result stays disputed and does not affect ratings until the organizer resolves it (UC-21). |
| UC-12 | View rating and level | Player | | See the NTRP-style level, its band and provisional status. The internal Glicko-2 rating is used by the system and is not shown. |
| UC-13 | View statistics and match history | Player | | See past matches, wins and losses, and level history |
| UC-14 | Match players by rating | — (system) | | Find players or teams with a similar rating. Used for suggestions, doubles pairs and round pairings. |
| UC-15 | Update player ratings | — (system) | | Recalculate the Glicko-2 ratings of everyone in a confirmed or resolved match, once per match |
| UC-16 | Create tournament | Organizer | | Set name, dates, format (singles or doubles), registration period and rules; edit or cancel the tournament before registration closes |
| UC-17 | Manage registrations | Organizer | | Accept or remove registrations, close sign-up and mark players who withdraw |
| UC-18 | Form doubles pairs automatically | Organizer | includes UC-14 | Pair players who registered individually into balanced doubles teams |
| UC-19 | Generate round pairings | Organizer | includes UC-14 | Pair players or teams for the next Swiss-style round: the first round by rating, later rounds by points and then rating, with no repeated opponents |
| UC-20 | Schedule matches | Organizer | | Assign times and courts to matches |
| UC-21 | Resolve disputed result | Organizer | includes UC-15 | Decide the correct score, or void the match, when players disagree. A resolved score updates ratings once. Not available to an organizer who played in the match. |
| UC-22 | Publish final standings | Organizer | | Finish the tournament and publish the final table |
| UC-23 | Invite to play and share contact | Player | extends UC-06 | Send an invitation to a player found through search; after the invitation is accepted, both players see the contact method the other shares (FR-45) |

## Relationships

- **«include»**: the included use case always runs as part of the base one. For example, confirming a result always updates ratings, and so does resolving a dispute with a corrected score.
- **«extend»**: the extending use case adds optional behaviour to the base one. For example, while registering for a doubles tournament, a player may invite a partner to register as a team.
- **Generalization**: Player and Tournament Organizer are both Registered Users.

Disputing a result is a separate use case rather than an extension of confirming it. Confirming always includes the rating update, so an extension of it would also update ratings, which a dispute must not do.

## Mapping to the project scope

Every item in the project scope is covered by at least one use case.

| Scope item | Use cases |
|---|---|
| User registration, authentication and player profiles | UC-01, UC-02, UC-03 |
| Tournament creation and management | UC-04, UC-16, UC-17, UC-22 |
| Singles and doubles tournament formats | UC-16, UC-07 |
| Individual and premade-team registration | UC-07, UC-08, UC-17 |
| Automatic doubles partner formation | UC-18, UC-14 |
| Tournament scheduling and match management (Swiss-style rounds) | UC-05, UC-19, UC-20 |
| Match result submission and confirmation | UC-09, UC-10, UC-11, UC-21 |
| Internal player rating (Glicko-2) | UC-15 |
| NTRP-inspired displayed player levels | UC-12 |
| Player statistics and match history | UC-13 |
| Rating-based matchmaking (project goal) | UC-06, UC-14 |

## Files

- `image-1.png`: earlier exported image (October 2026), kept for history; the Mermaid block at the top of this file is the editable source and the current version.
