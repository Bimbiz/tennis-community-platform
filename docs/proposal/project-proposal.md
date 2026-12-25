# Project Proposal and Scope

**Project title:** Development of a Mobile Application for the Amateur Tennis Community with Automatic Rating Calculation and Matching of Pairs  
**Project:** Amateur Tennis Community Platform  
**Educational program:** Software Engineering  
**Team:** Timur Bizinskiy (SE-2412) — Mobile Development; Arlan Tulegenov (SE-2429) — Backend Development  
**Academic supervisor:** Zhibek Sarsenova, Senior Lecturer  
**Document status:** v0.3 — updated for Capstone PA1 (December 2026): added success criteria (section 12) and research question, baseline and metrics (section 13); supervisor's review of the first pre-defence is in `docs/requirements/Supervisor's review.md`  

## 1. Project Overview

The project proposes a cross-platform mobile application for amateur tennis players and tournament organizers. It will provide a unified way to publish tournaments, register players, form singles matchups and doubles teams, record match outcomes, and maintain automatically updated player ratings. Tournament-specific rules and scheduling will be handled on the backend, while players and organizers will interact through the mobile client.

## 2. Problem Statement

Amateur tennis activities are often coordinated through messaging groups and other informal channels. As a result, information about available tournaments and participants can become fragmented, organizer workflows require manual coordination, and players may struggle to find suitably matched competition. Skill levels can also be difficult to compare consistently when participation histories differ.

The proposed system seeks to make tournament participation and organization more structured, and to investigate how match-based rating calculations can support more balanced matchmaking. These are preliminary problem assumptions to be checked through interviews with potential users and comparison with existing platforms.

## 3. Target Users

- **Amateur tennis players:** discover and join tournaments, register individually or with a doubles partner, view scheduled matches, confirm results, and track their progress.
- **Tournament organizers:** create tournaments, manage registration and participants, initiate team and match formation, and oversee results.
- **Local tennis communities and clubs:** potential users of a shared tournament-management workflow.

A single account may participate as a player and organize tournaments, subject to authorization rules.

## 4. Project Aim

To design, implement, and evaluate a cross-platform system that supports amateur tennis tournament management, rating-informed opponent and partner matching, and automated player rating updates based on confirmed match results.

## 5. Project Objectives

1. **Investigate user needs and existing solutions:** collect feedback from potential players and organizers, review relevant literature, and compare current tennis-related platforms.
2. **Specify and design the system:** define verifiable functional and non-functional requirements; design the client–server architecture, core data entities, API contracts, and mobile user flows.
3. **Develop the tournament workflow:** implement user profiles, tournament creation and registration, singles participation, doubles team registration/formation, and match scheduling for the Swiss-style system, selected as the first competition system.
4. **Develop and assess the rating mechanism:** implement the selected internal rating method (Glicko-2, with Elo as a fallback and comparison baseline), explore its conversion into a clearly labelled NTRP-inspired displayed level, and evaluate matchmaking and rating behaviour using defined metrics.
5. **Integrate and verify the application:** connect the Flutter client with the FastAPI backend and carry out functional, integration, usability, and algorithmic testing.

## 6. Proposed Solution and Technical Approach

- **Mobile client:** Flutter / Dart; player and organizer interfaces, navigation, client-side validation, API integration, and error handling.
- **Backend:** Python / FastAPI in a modular monolithic architecture; authentication, tournament lifecycle, registrations, match and team formation, results, and rating calculations.
- **Communication:** REST/JSON with a documented OpenAPI contract.
- **Data storage:** PostgreSQL as the relational database (selected); an optional offline cache on the phone with Drift (a "could have" feature). Session tokens are kept in the phone's secure storage.
- **Rating:** an internal Glicko-2 score (selected; plain Elo is kept as a fallback and as a comparison baseline); the public-facing NTRP-inspired category will be derived through a conversion approach that must be justified and tested, not presented as an official USTA NTRP rating.

The technology choices are justified in the technology comparison (`docs/comparisons/technology-alternatives.md`).

## 7. Project Scope

### 7.1 Core Scope (planned first working release)

The core scope corresponds to the **Must** requirements in `docs/requirements/requirement-priorities-and-acceptance-criteria.md`. Should items (for example match history, provisional-rating markers, availability and distance filters, and in-app next-match information) are targeted for the first release if time allows.

- Account registration with privacy-notice consent, login, sign-out, account deletion, and basic player profiles.
- Initial self-assessment of playing level, clearly distinguished from the calculated rating.
- Tournament creation, publishing, registration windows, and participant management.
- **Singles and Doubles** as participation formats.
- Doubles registration with an existing partner (subject to both players' confirmation) or individual registration for automatic partner formation before tournament start.
- Generation and presentation of matches for the **Swiss-style system**, selected as the first competition system.
- Match result submission by a player, confirmation or dispute by the opponent, and dispute resolution by the organizer.
- Internal rating updates after confirmed results, with a user-friendly displayed level.
- Rating-based opponent and partner search by level.
- Basic organizer and player screens, including loading, empty, and error states.

### 7.2 Planned Extensions (subject to time and validation)

- Additional competition systems from the candidate set: Single Elimination, Double Elimination, Round Robin / Box Leagues, and King of the Court / Ladder. These are candidates, not a commitment to deliver every format. The rules and classification of King of the Court / Ladder will be determined during requirements analysis.
- Push notifications (in-app next-match information is part of the Should scope) and real-time updates.
- Recording casual matches outside tournaments, and deciding after evaluation whether they affect ratings.
- Expanded statistics, visualizations, maps, and court discovery.
- More advanced tournament administration and organizer tools.

### 7.3 Out of Scope for the Initial Release

- Court booking, payment processing, and ticketing.
- Professional federation certification or issuance of **official** NTRP ratings.
- A separate web administration application.
- Full support for all proposed competition systems in the first release.
- Large-scale production deployment or guarantees of commercial-grade capacity.

## 8. Key Business Rules and Assumptions

- A tournament organizer selects Singles or Doubles and defines applicable registration rules.
- In Doubles, confirmed premade teams remain intact; automatic pairing applies only to unpaired participants.
- Doubles teams are formed before tournament play begins and remain fixed during that tournament under the initial rules.
- A player must not occupy more than one team position in the same tournament.
- A submitted result counts only after the opponent confirms it. If the opponent disputes it, the organizer resolves the dispute and the resolved result counts. An organizer cannot resolve a dispute in a match they played.
- Confirmed match results update the internal player rating exactly once; corrections are recorded in an audit trail, and affected ratings are recalculated from the rating history.
- In the first release, only tournament matches affect ratings.
- A player's initial displayed self-assessment is not treated as a verified competitive level.
- The method for rating doubles outcomes, initial rating uncertainty, and public-rating conversion remains subject to research and testing.

## 9. Expected Outcomes and Deliverables

1. A documented requirements specification and project scope, supported by relevant user evidence and literature.
2. Architectural diagrams, a documented API contract, and an interactive mobile UX prototype.
3. Source code for a functioning Flutter client and FastAPI backend implementing the agreed core workflow.
4. An implemented and evaluated internal rating mechanism, together with a clearly described method for presenting a user-facing skill category.
5. Test cases, evaluation results, known limitations, and a traceable GitHub/YouTrack development history showing each team member's contributions.

## 10. Engineering Complexity

The project combines multiple interacting engineering problems: authorization across player and organizer workflows; modelling tournaments, registrations, teams, matches, and results; preserving data integrity when multiple players register or results are confirmed; algorithmic team/match formation and rating updates; and robust mobile–server integration. These components require coordinated architectural decisions, testable requirements, and verification beyond a static user-interface prototype.

## 11. Validation and Scope Control

The team will validate assumptions with potential users and the supervisor. A baseline implementation will be assessed through functional acceptance tests, integration checks, selected usability scenarios, and rating/matchmaking metrics defined in the Verification and Evaluation Plan. After the joint scope review, the team selected the Swiss-style system as the first competition system, PostgreSQL as the database and Glicko-2 as the rating algorithm; the implementation milestones are described in `docs/project-management/project-milestones.md`. Rating parameters, the Flutter state-management library, the backend ORM and hosting remain to be decided in milestones 2 and 4.

**PA1 note:** PA1 (Capstone, December 2026) assesses problem definition, evidence, related work, scope and success criteria; a working application is not required at this stage. The first pre-defence took place on 24 October 2026; the supervisor's review is in `docs/requirements/Supervisor's review.md`.

## 12. Success Criteria

Each criterion can be checked at the end of the course. Thresholds are taken from the existing requirements and the Verification and Evaluation Plan (`docs/testing/verification-and-evaluation-plan.md`); none of them is reported as achieved yet.

| ID | Success criterion | How it is verified | Linked requirements |
|---|---|---|---|
| SC-1 | A Swiss-style tournament with 8 players can be created, joined, played through all rounds, have its results submitted and confirmed, and show final standings, entirely from the mobile app with the real backend. | Scripted end-to-end demonstration, recorded | FR-19–FR-22, FR-25–FR-28, FR-31 |
| SC-2 | Swiss-style rounds for test tournaments of 7, 8, 9 and 12 participants contain only eligible players, no repeated pairings and correct byes. | Automated tests | FR-25 |
| SC-3 | A confirmed or organizer-resolved result changes ratings exactly once; pending, voided and replayed confirmations change nothing; a failed operation leaves no partial rating update. | Automated unit and integration tests, including Glickman's Glicko-2 example | FR-02, FR-03, FR-29, FR-30, NFR-13 |
| SC-4 | Automatic doubles formation keeps confirmed premade teams, places each player in at most one team and reports any unpaired remainder. | Automated tests with odd/even and premade-team scenarios | FR-23, FR-24 |
| SC-5 | Glicko-2 and Elo are evaluated against the static starting-level baseline (and UTR and WTN where available) on the same held-out archival matches, with winner accuracy, AUC, Brier score, log loss and calibration reported; the amateur pilot is reported descriptively. | Evaluation report with data source and parameters | section 13 below |
| SC-6 | In a moderated test with at least 5 participants, at least 4 complete registration with self-assessment, finding a tournament and locating their next match without help. | Usability test log | NFR-10, NFR-11 |
| SC-7 | With 30 concurrent simulated users for 10 minutes, at least 95% of read requests finish within 1.5 s and at least 95% of write operations within 3 s. | Load-test report with environment description | NFR-01, NFR-02 |
| SC-8 | Authorization, token-revocation and secret-handling checks pass; no secrets are committed to the repository. | Automated security tests and repository review | NFR-04, NFR-05, NFR-19, NFR-20 |
| SC-9 | Every Must requirement has a recorded result (passed, failed, not run or deferred) and all Must requirements in the MVP are passed. | Traceability table in the evaluation report | All Must FR/NFR |
| SC-10 | Both team members can set up and run the backend, the app and the tests from the README on a clean environment. | Setup check by each member | NFR-16, NFR-17 |

## 13. Research Question, Baseline and Metrics

**Research question.** Do Elo and Glicko-2 estimate amateur tennis players' competitive level more accurately than the players' initial self-assessed levels? (From the research gap in the critical literature review, section VII.)

Revised in December 2026 after the supervisor's feedback: one pilot tournament gives too few matches to answer this question, so it is answered in two studies (details in `docs/testing/verification-and-evaluation-plan.md`, section 4):

- **RQ1, archival study (main):** Do Elo and Glicko-2 predict match outcomes in lower-level competitive tennis more accurately than a static starting-level baseline, and how close do they come to UTR and WTN? Data: public chronological match archives (junior and collegiate results with UTR and WTN; lower-level professional results).
- **RQ2, amateur pilot (exploratory):** In an amateur community, how do self-assessed levels compare with the levels that Elo and Glicko-2 assign after a few matches, and is the workflow feasible? Data: consented, anonymised pilot results; reported descriptively.

**Baselines.**

- *Static starting level:* the first available level held constant (the self-assessed level in the pilot), converted to a win probability with a mapping fitted only on training data.
- *Established ratings (archival study):* UTR and WTN values recorded before each match, where available.
- *Algorithmic baseline:* plain Elo with a K-factor fixed before the final evaluation; Glicko-2 is the selected method.
- *Optional:* an organizer or coach estimate collected before the pilot matches, only if it is actually collected.

**Metrics** (computed on a later, held-out chronological window; each match is predicted before its result is applied):

| Metric | What it shows |
|---|---|
| Winner prediction accuracy | Share of matches where the higher-rated player won |
| AUC | Discrimination across all probability thresholds; used by published tennis rating studies, so results are comparable |
| Brier score | Mean squared error of the predicted win probability (lower is better) |
| Log loss | Penalises confident wrong predictions (lower is better) |
| Calibration by probability bins | Whether predicted probabilities match observed win rates |
| Cold-start and inactivity subsets | Whether each method works for new players and players returning after a break |
| Matching balance | Distribution of deviation from a 50% predicted win chance for suggested pairings |

**Data.** Archival study: public match archives, used under their licences. Pilot: consented, anonymised match results from the app. Simulated data verifies the implementation but is not used to claim real-world superiority. Archival data are not amateur data, so results transfer to amateurs only partly; the pilot is reported descriptively without claiming that one method is better.
