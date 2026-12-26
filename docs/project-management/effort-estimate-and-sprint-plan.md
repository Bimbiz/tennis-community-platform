# Effort Estimate and Sprint Plan

**Project:** Amateur Tennis Community Platform  
**Task:** ATC-41 (PA2)  
**Status:** draft, 25 December 2026, to be reviewed by both team members. Replaces the dates in `project-milestones.md`, which assumed that milestone 2 would finish in November 2026.

## 1. Where we are

Milestone 1 (research and planning) is complete and was extended for PA1. Milestone 2 (design and architecture) is late: it was planned for November 2026, but the work started only in December. PA2 (27 December 2026) covers part of it: traceability, standards check, diagrams including the ER diagram (ATC-46), the first ADRs (ATC-45), the main missing screens (ATC-43) and CI (ATC-49). The OpenAPI specification, the database schema with migrations, the Docker setup, the remaining screens and the remaining ADRs are left for sprints S1 and S2. The proof of concept of the rating module (ATC-44) was built early, because it is the riskiest component, so E13 does not start from zero; its estimate will be lowered after the review. The plan below starts from 28 December 2026 and moves the later milestones accordingly. The final defence date (June 2027) does not move; if we fall behind, we cut Could and then Should requirements, as stated in the risk register.

## 2. Estimation method

- **Unit:** person-hours of focused work, including code review and documentation for the task.
- **Technique:** three-point (PERT) estimate for each major task: E = (O + 4M + P) / 6, where O is optimistic, M most likely and P pessimistic. The O, M and P values are a first draft prepared with an AI assistant and still have to be checked and corrected by the person who owns each task; they are revised at each sprint review.
- **Uncertainty:** tasks we have not done before (Docker and CI setup, Flutter after a break, Glicko-2 tuning) have a wider O to P range.
- **Capacity assumption:** about 10 hours per person per week during the Capstone course (the course workload is about 150 hours per student, part of which goes to reports) and about 8 hours per week during the production internship. Holidays from 31 December to 2 January and the exam weeks are treated as low-capacity weeks.

## 3. Effort estimate per major task

| ID | Milestone | Task | Owner | O (h) | M (h) | P (h) | E (h) | Depends on | Requirements |
|---|---|---|---|---|---|---|---|---|---|
| E1 | M2 | ER diagram and database schema with migrations | Arlan | 6 | 10 | 16 | 10.3 | - | FR-16 to FR-42 |
| E2 | M2 | OpenAPI specification of the main flows and a mock server | Arlan, Timur | 8 | 12 | 20 | 12.7 | E1 | All Must FR |
| E3 | M2 | Figma: missing screens (opponent and partner search, result confirmation and dispute, organizer resolution, my next match) and label fixes | Timur | 8 | 12 | 18 | 12.3 | - | FR-05, FR-10, FR-27 to FR-29 |
| E4 | M2 | Remaining technology decisions as ADRs (ORM, Flutter state management, hosting in Kazakhstan, rating parameters) | Arlan, Timur | 4 | 6 | 10 | 6.3 | - | NFR-05, standards check |
| E5 | M2 | Docker setup for backend and database; CI running the tests on every pull request | Timur | 4 | 8 | 14 | 8.3 | PoC | NFR-16, NFR-17 |
| E6 | M2 | Interviews with 2 or 3 tournament organizers (if reachable), ATC-56, due 17 January 2027 | Arlan, Timur | 3 | 6 | 10 | 6.2 | - | Risk 9 |
| E7 | M3 | Backend: registration, login, revocable sessions, account deletion, profiles | Arlan | 16 | 24 | 36 | 24.7 | E1, E2 | FR-12, FR-16 to FR-18, FR-34, FR-37, NFR-19 to NFR-21 |
| E8 | M3 | Backend: tournaments, registrations, doubles teams, organizer management | Arlan | 16 | 24 | 36 | 24.7 | E7 | FR-19 to FR-23, FR-32 |
| E9 | M3 | Backend: Swiss rounds by points, schedule, final standings | Arlan | 12 | 18 | 28 | 18.7 | E8 | FR-25, FR-26, FR-31 |
| E10 | M3 | Backend: result submission, confirmation, disputes, resolution, audit trail | Arlan | 14 | 20 | 30 | 20.7 | E8 | FR-03, FR-27 to FR-29, FR-41, FR-42 |
| E11 | M3 | App: project structure, navigation, generated API client, auth and profile screens | Timur | 16 | 24 | 38 | 25.0 | E2 | FR-12, FR-16 to FR-18, FR-34 |
| E12 | M3 | App: tournament list and page, organizer screens, result entry and confirmation screens | Timur | 24 | 34 | 50 | 35.0 | E11, E3 | FR-09, FR-19 to FR-22, FR-27, FR-28 |
| E13 | M4 | Rating module: Glicko-2 and Elo behind one interface, exactly-once update in the confirmation transaction (extends the PoC) | Arlan | 10 | 16 | 26 | 16.7 | E10, PoC | FR-01 to FR-03, FR-30, NFR-13 |
| E14 | M4 | Rating-based Swiss pairing, automatic doubles pairs, opponent and partner search | Arlan | 14 | 22 | 34 | 22.7 | E9, E13 | FR-05, FR-24, FR-25 |
| E15 | M4 | Simulation script, rating parameter tuning, comparison of pairing rules (Monrad, Dutch, Burstein) | Arlan, Timur | 8 | 12 | 20 | 12.7 | E13 | Research question |
| E16 | M4 | App: rating, statistics, match history, search screens | Timur | 16 | 24 | 36 | 24.7 | E12, E14 | FR-01, FR-04, FR-05, FR-11, FR-40 |
| E17 | M5 | Automated tests to cover all Must requirements; end-to-end test of the main flow | Arlan, Timur | 16 | 24 | 36 | 24.7 | E13, E16 | NFR-17, SC-9 |
| E18 | M5 | Load and security tests | Timur | 8 | 12 | 20 | 12.7 | E17 | NFR-01, NFR-02, NFR-04 to NFR-06 |
| E19 | M5 | Pilot tournament and usability tests (5 participants) | Timur | 10 | 16 | 24 | 16.3 | E16 | NFR-10, NFR-11, SC-6 |
| E20 | M5 | Rating evaluation against the self-assessment baseline | Arlan, Timur | 8 | 14 | 22 | 14.3 | E15, E19 | SC-5 |
| E21 | M6 | Deployment, final Android build, bug fixing after feature freeze | Arlan, Timur | 12 | 18 | 28 | 18.7 | E17 | SC-10 |
| E22 | M6 | Thesis chapters, final diagrams, presentation and demo video | Arlan, Timur | 30 | 45 | 70 | 46.7 | E20 | Final defence |

**Totals.** Milestone 2: 56 h; milestone 3: 149 h; milestone 4: 77 h; milestone 5: 68 h; milestone 6: 65 h. Overall about 415 person-hours: Arlan about 210 h, Timur about 205 h (shared tasks are split equally).

**Feasibility.** From 28 December 2026 to mid-June 2027 there are about 24 working weeks. At 8 to 10 hours per week this gives 190 to 240 hours per person, which covers the estimate with little reserve. The reserve comes from the cuts listed in section 6.

## 4. Schedule with milestones

| Milestone | Period | Main result | Ends with |
|---|---|---|---|
| M1 Research and planning | Sep to Oct 2026 | Requirements, comparisons, plan | Done (first pre-defence, PA1) |
| M2 Design and architecture | 28 Dec 2026 to 10 Jan 2027 (moved from November) | Schema with migrations, OpenAPI, remaining screens and ADRs, Docker | Design review by both members and the supervisor |
| M3 Core implementation | 11 Jan to 28 Feb 2027 | An 8-player tournament runs end to end in the app (SC-1) | Internal demo |
| M4 Rating and matchmaking | 1 Mar to 4 Apr 2027 | Glicko-2 and Elo, rating-based pairing, search | Internal demo |
| M5 Testing and evaluation | 5 Apr to 16 May 2027 | Tests for all Must requirements, pilot, usability test, rating evaluation | Evaluation report |
| M6 Final integration | 17 May to June 2027 | Deployment, thesis, presentation | Final defence |

**Second pre-defence: 23 January 2027.** The university announced the date on 26 December 2026. We had expected it at the end of milestone 4, in spring, so it now falls into sprint S2. We show the core scenario of the midterm prototype (tournament, Swiss round, confirmed result, updated rating), the finished design and the answers to the feedback of the first pre-defence. The parts planned for milestone 4 are shown as a plan and not as finished work.

## 5. Sprint plan for the remaining Capstone weeks

Two-week sprints in YouTrack. Each sprint ends with a short review of what works and an update of the risk register.

| Sprint | Dates | Goal | Arlan | Timur | Capacity (h, Arlan / Timur) | Planned (h, Arlan / Timur) |
|---|---|---|---|---|---|---|
| S1 | 28 Dec 2026 to 10 Jan 2027 | Finish design (end of M2) | E1 database schema with migrations; E4 remaining ADRs with Timur; E2 OpenAPI started | E3 remaining Figma screens; E5 Docker setup; E4 ADR (state management) | 16 / 16 (holidays) | 17 / 24 |
| S2 | 11 to 24 Jan 2027 | First vertical slice: sign-up and sign-in work from the app; second pre-defence on 23 January (code freeze and rehearsal from 20 January) | E2 OpenAPI finished; E7 auth and profiles | E2 mock server; E11 app structure, auth and profile screens | 20 / 20 | 27 / 26 |
| S3 | 25 Jan to 7 Feb 2027 | Tournaments can be created and joined | E8 tournaments and registrations | E11 finished; E12 tournament screens started | 20 / 20 | 25 / 20 |

S1 and S2 are over capacity by 1 to 8 hours per person. The planned hours of S1 include the full estimates of E1, E3 and E5, so the parts finished in PA2 reduce this overrun. The preparation of the second pre-defence also takes time from S2, so a part of E7 and E11 may move to S3. If the overrun stays, E6 (organizer interviews) moves to M5, where the pilot tournament gives access to organizers, and E2 is limited to the endpoints needed for S2 and S3.

## 6. Dependencies and cuts

- E2 (OpenAPI) blocks the app work in E11 and E12; until it is finished, the app uses the mock server.
- E1 (schema) blocks all backend implementation in M3.
- E13 (rating) needs confirmed results from E10, and E14 needs E9 and E13.
- E19 and E20 need a deployed backend on hosting allowed for personal data (see the standards check: data stored in Kazakhstan).
- **Order of cuts if late:** Could requirements (FR-13 to FR-15, FR-43, FR-44), then Should requirements (FR-06 to FR-08, FR-35, FR-36, FR-38 to FR-40), then the fallbacks from the risk register (plain Elo instead of Glicko-2, organizer-confirmed pairings).

## 7. Responsibilities

Arlan owns the backend (E1, E7 to E10, E13, E14). Timur owns the mobile app, the prototype and the test infrastructure (E3, E5, E11, E12, E16, E18, E19). Shared tasks (E2, E4, E6, E15, E17, E20 to E22) have both owners; one of them is named as the YouTrack assignee and the other reviews. Every pull request is reviewed by the other member before merging.
