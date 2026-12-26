# Mobile Application UI/UX Prototype

## Project
Amateur Tennis Community Platform

## Figma Prototype
[View Interactive Prototype](https://www.figma.com/design/sE4gEJWR9tk9OnSE8iT5mX/ATC-prototype?node-id=0-1&t=FzblQIyH5qE6NiE9-1)

## Description
This prototype demonstrates the main user interfaces and workflows of the Amateur Tennis Community Platform mobile application.

The application allows amateur tennis players to discover tournaments, register for singles and doubles competitions, view their NTRP-style skill level, and track tournament match results.

A match result is submitted by one player and confirmed or disputed by the opponent. If the opponent disputes it, the tournament organizer resolves the dispute. Only confirmed or resolved results affect the internal rating (FR-03, FR-28, FR-29).

## Included Screens

| # | Screen | File |
|---|---|---|
| 1 | Login | [Login.png](<Login.png>) |
| 2 | Registration | [Registration.png](<Registration.png>) |
| 3 | Home | [Home.png](<Home.png>) |
| 4 | Tournaments | [Tournaments.png](<Tournaments.png>) |
| 5 | Tournament Details | [Tournaments Details.png](<Tournaments Details.png>) |
| 6 | Match Details (player who submitted the result) | [Match Details.png](<Match Details.png>) |
| 7 | Match Details (opponent: confirm or dispute) | [Match Details (Opponent).png](<Match Details (Opponent).png>) |
| 8 | Match Details (organizer: resolve a dispute) | [Match Details (Organizers).png](<Match Details (Organizers).png>) |
| 9 | Rating | [Rating.png](<Rating.png>) |
| 10 | Player Profile | [Player Profile.png](<Player Profile.png>) |
| 11 | Tournament Participants | [Tournament Participants.png](<Tournament Participants.png>) |
| 12 | Find Player | [Find Player.png](<Find Player.png>) |
| 13 | Invite to Play | [Invite to Play.png](<Invite to Play.png>) |
| 14 | Accepted Invitation | [Accepted Invitation.png](<Accepted Invitation.png>) |

## Clickable flows

| Flow in Figma | Steps | Requirements |
|---|---|---|
| Flow 1 (starts at Login) | Login, Home, Find Player, Invite to Play, Accepted Invitation | FR-05 to FR-07, FR-45 |
| Flow 1 (starts at Login) | Login, Home, Tournaments, Tournament Details, Tournament Participants | FR-22, FR-32 |
| Opponent confirms result | Match Details (Opponent) | FR-27, FR-28 |
| Organizer resolves dispute | Match Details (Organizers) | FR-29 |

In the prototype, "Send invitation" opens the accepted state directly. In the application the other player has up to 7 days to answer (FR-45).

## Notes
- The prototype was created using Figma.
- The screens contain demonstration data.
- Players see an NTRP-style level (for example 3.5) with its band (for example Intermediate). The internal Glicko-2 rating is used by the system and is not shown (see the FR-01 clarification in `docs/requirements/interview-findings-requirements.md`). The level is NTRP-inspired, not an official USTA NTRP rating.
- In the first release, only confirmed or resolved tournament matches affect player ratings.
- Some interactions are represented as visual concepts and will be implemented during development.

## Changes made for PA2 (December 2026)

The supervisor asked how a player contacts an opponent found through search, and that the prototype matches the requirements (25 December 2026).

| Change | Requirements |
|---|---|
| New screens Find Player, Invite to Play and Accepted Invitation. Contact details are shown only after the invitation is accepted | FR-05 to FR-07, FR-45, NFR-08 |
| "Find Player" button on Home instead of "My Rating" (the rating stays available from the level card and the navigation bar) | FR-05 |
| Match Details (player): "Waiting for your opponent to confirm" instead of "Awaiting Organizer Approval" | FR-27, FR-28 |
| New screen Match Details (opponent) with "Confirm" and "Dispute" | FR-28 |
| Match Details (organizer): "Correct score" and "Void match" for disputed matches instead of "Approve" and "Reject" | FR-29 |
| Home and Rating: results are confirmed by the opponent or resolved by the organizer, not approved by the organizer | FR-03 |
| One label, "NTRP-style level", on all screens | FR-01 |
| Tournament Participants: the "Provisional" rating status is shown separately from the registration status | FR-04 |
| Login: "Sign Up" instead of "Sign In" for new users | FR-34 |
| `Find Player.png` was an identical copy of `Tournament Participants.png`; it now shows the real search screen | FR-05 |

## Still to be designed

1. **Registration and Login:** an "Area" field and a privacy-notice checkbox on Registration (FR-12, FR-34, NFR-09); "Forgot password?" on Login (FR-35).
2. **Home:** a "My next match" card with the opponent, time and court (FR-10, NFR-11).
3. **Rating:** "Self-assessed" until the first confirmed match (FR-33) and the date of the last match next to "Provisional" (FR-04).
4. **Search and invitations:** a player card with level history; the lists of received and sent invitations with "Accept" and "Decline"; the choice of the contact to share in profile settings (FR-40, FR-45, NFR-08). Currently an invitation is opened directly from the search results.
5. **Match results:** result submission (FR-27); the states after "Confirm", "Dispute", "Correct score" and "Void match" (FR-28, FR-29).
6. **Tournaments:** team view of participants in doubles, team invitation and its acceptance (FR-23), final standings (FR-31), and organizer screens for creating a tournament, managing registrations, pairings and the schedule.
7. **Account:** settings with the privacy notice and account deletion (FR-37).

## Status
Updated for PA2 (ATC-43). The first version was prepared for the first pre-defense.
