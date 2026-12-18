# Project Charter

**Project:** Amateur Tennis Community Platform  
**Title:** Development of a Mobile Application for the Amateur Tennis Community with Automatic Rating Calculation and Matching of Pairs  
**Course:** Capstone Project (CP 2026), 6B06102 Software Engineering  
**Team:** Timur Bizinskiy (SE-2412), Arlan Tulegenov (SE-2429)  
**Academic supervisor:** Zhibek Sarsenova, Senior Lecturer  
**Repository:** https://github.com/Bimbiz/tennis-community-platform  
**Status:** Prepared for PA1. This charter summarises decisions already documented in the repository; the linked documents remain the source of truth.

## 1. Problem

Amateur tennis players in our target community find tournaments, partners and opponents through messaging groups, friends and coaches. All three interviewed players named not knowing an opponent's level as the main barrier to choosing who to play with, and none of them had access to a shared, up-to-date rating (findings F1, F3 in `docs/requirements/interview-findings-requirements.md`). Tournament results and next opponents are posted in WhatsApp/Telegram chats, where they are hard to find (F7, single source).

## 2. Stakeholders

| Stakeholder | Interest | How involved |
|---|---|---|
| Amateur tennis players | Find opponents and partners of a similar level; see a fair, current rating; see tournament results and their next match | Interviewed (3 players); future usability-test and pilot participants |
| Tournament organizers (community and club) | Publish tournaments, manage registration, form doubles teams and Swiss-style rounds, resolve disputed results | Not yet interviewed; planned (risk 9 in the risk register) |
| Local clubs and communities (e.g. the ~400-player Astana community mentioned by P1) | A shared tournament workflow; source of first users | Planned pilot partner |
| Academic supervisor and Capstone instructor | Feasible scope, engineering complexity, evidence-based decisions | Review at PA1 and later assessments |
| Development team (Timur, Arlan) | Deliver and defend a working, tested system | Build and evaluate the system |

## 3. Aim and objectives

**Aim.** Design, implement and evaluate a cross-platform system that supports amateur tennis tournament management, rating-informed opponent and partner matching, and automatic rating updates from confirmed match results.

**Objectives** (from `project-proposal.md`, section 5):

1. Investigate user needs and existing solutions (interviews, literature review, system comparison).
2. Specify and design the system (verifiable FR/NFR, architecture, data model, API contract, mobile flows).
3. Develop the tournament workflow (profiles, tournaments, Singles/Doubles registration, Swiss-style rounds, results).
4. Develop and assess the rating mechanism (Glicko-2 with an Elo baseline, NTRP-inspired displayed level, defined metrics).
5. Integrate and verify the application (functional, integration, usability and algorithmic testing).

## 4. Scope

**In scope (agreed MVP).** The MVP is the set of **Must** requirements in `docs/requirements/requirement-priorities-and-acceptance-criteria.md`:

- Account registration with privacy-notice consent, sign-in, sign-out, account deletion, player profile with a self-assessed starting level.
- Tournament creation, publishing, registration windows and participant management by authorised organizers.
- Singles and Doubles; doubles registration with a confirmed partner or individually for automatic partner formation.
- Swiss-style rounds (the first and only competition system in the MVP), schedule and final standings.
- Result submission, confirmation or dispute by the opponent, dispute resolution by the organizer, audit trail.
- Glicko-2 rating updates after confirmed results (exactly once), NTRP-inspired displayed level, opponent and partner search by level.

**Out of scope for the first release.** Court booking, payments and ticketing; official NTRP/federation ratings; a web admin panel; competition systems other than Swiss-style; large-scale production deployment. Should/Could items (push notifications, offline cache, distance filters, casual matches) are delivered only after all Must items pass.

## 5. Success criteria

The criteria are listed in `project-proposal.md`, section 12, with the requirement each one is checked against. In short: an 8-player Swiss tournament runs end to end in the app; Swiss pairing, doubles formation and rating-integrity tests pass; Glicko-2 and Elo are evaluated against the self-assessment baseline with the planned metrics; at least 4 of 5 usability participants complete the core tasks unaided; performance and security NFR checks pass; every Must requirement has a recorded test result.

## 6. Prior-work snapshot

| Area | What already exists | What we take from it |
|---|---|---|
| Rating systems | Elo, Glicko/Glicko-2, UTR, WTN; tennis studies evaluate ratings by match-outcome prediction [lit. review section II–III] | Use Glicko-2 for uncertainty and inactivity; evaluate with held-out prediction metrics |
| Existing products | UTR Sports, Playtomic, Global Tennis Network, ITF WTN, Tennis League TS (`docs/comparisons/existing-systems-comparison.md`) | Calculated levels are the norm; none found combining rating, partner search and simple tournament tools for local communities in Kazakhstan |
| Tournament design | Operational-research work on format, seeding, draw and scheduling [lit. review section V] | Start with one rule-based format (Swiss-style); no general scheduling optimiser |
| Team's own work | RMT course project: simulation comparing NTRP, Elo and Glicko-2 | Basis for the rating evaluation plan |

## 7. Individual responsibilities

| Member | Main area | Responsibilities |
|---|---|---|
| Timur Bizinskiy | Mobile development (Flutter/Dart) | Mobile app structure and navigation, API client from OpenAPI, all player and organizer screens, Figma prototype, client-side validation and error states, usability tests |
| Arlan Tulegenov | Backend development (Python/FastAPI) | Authentication and sessions, tournament lifecycle, registrations and team formation, Swiss-style pairing, results and disputes, database and API specification |
| Both | Shared | Rating module (Glicko-2 and Elo) and its simulation, requirements, interviews, literature review, comparisons, architecture diagrams, rating evaluation, code review of each other's pull requests, documentation |

Detailed task ownership is tracked in YouTrack (issues ATC-XX), and each branch, commit and pull request references its issue ID.

## 8. Key risks

See `docs/project-management/project-risks-and-dependencies.md`. The most important for PA1: no organizers interviewed yet (risk 9); a large MVP for a two-person team (fallbacks: plain Elo, organizer-confirmed pairings); too few local users for meaningful rating data (pilot through an existing club).
