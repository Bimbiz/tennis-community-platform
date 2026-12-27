# Requirements Traceability Matrix

**Project:** Amateur Tennis Community Platform  
**Task:** ATC-35 (PA2)  
**Status:** v1.0, December 2026

## Purpose

Each requirement ID is linked to one acceptance test ID. The acceptance criterion itself (what must be observed) is in `requirement-priorities-and-acceptance-criteria.md`; the measurement conditions are in `docs/testing/verification-and-evaluation-plan.md`. This matrix adds the test ID, the test level, where the test will live and the milestone in which it is run, so that every Must requirement can be checked at the end of the project.

## Conventions

- **Test ID:** `AT-<n>` for FR-<n>, `AT-N<n>` for NFR-<n> (for example FR-25 is tested by AT-25, NFR-13 by AT-N13). Automated tests carry the test ID in their name or docstring.
- **Test level:** Unit (one module, no database), API integration (FastAPI test client with a test database), End-to-end (mobile app against the backend), Manual, Usability test, Load test, Review (inspection of configuration, forms or documents).
- **Milestone:** M3 core implementation, M4 rating and matchmaking, M5 testing and evaluation, M6 final integration (see `docs/project-management/project-milestones.md`).
- **Status:** Planned, PoC (covered by the PA2 proof of concept), Implemented, Passed, Failed, Deferred. Statuses are updated when tests are merged. "Passed (prototype)" means an automated test in the repository passes against the MTR backend prototype; the test may be extended when the full feature is built (for example real sign-in instead of the prototype user header). "Partly (prototype)" means only part of the acceptance criterion is implemented and tested.

## Functional requirements

| Requirement | Priority | Acceptance test | Test level | Location | Milestone | Status |
|---|---|---|---|---|---|---|
| FR-01 | Must | AT-01 | API integration, Manual | tests/backend/rating; mobile profile screen | M4 | Planned |
| FR-02 | Must | AT-02 | Unit | tests/backend/rating/test_glicko2.py | M4 | Passed (prototype) |
| FR-03 | Must | AT-03 | API integration | tests/backend/rating/test_apply_result.py, tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-04 | Should | AT-04 | Unit, Manual | tests/backend/rating | M4 | Planned |
| FR-05 | Must | AT-05 | API integration | tests/backend/matchmaking | M4 | Planned |
| FR-06 | Should | AT-06 | API integration | tests/backend/matchmaking | M4 | Planned |
| FR-07 | Should | AT-07 | API integration | tests/backend/matchmaking | M4 | Planned |
| FR-08 | Should | AT-08 | Unit | tests/backend/matchmaking | M4 | Planned |
| FR-09 | Should | AT-09 | End-to-end (app + API) | mobile tournament page | M3 | Planned |
| FR-10 | Should | AT-10 | End-to-end (app + API) | mobile next-match card | M3 | Planned |
| FR-11 | Should | AT-11 | API integration | tests/backend/results | M3 | Planned |
| FR-12 | Must | AT-12 | Manual | mobile onboarding flow | M3 | Planned |
| FR-13 | Could | AT-13 | API integration | tests/backend/tournaments | M4 | Planned |
| FR-14 | Could | AT-14 | Manual | court integration (if delivered) | M6 | Planned |
| FR-15 | Could | AT-15 | API integration | tests/backend/tournaments | M3 | Planned |
| FR-16 | Must | AT-16 | API integration | tests/backend/auth | M3 | Planned |
| FR-17 | Must | AT-17 | API integration | tests/backend/auth | M3 | Planned |
| FR-18 | Must | AT-18 | API integration | tests/backend/users | M3 | Planned |
| FR-19 | Must | AT-19 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-20 | Must | AT-20 | API integration | tests/backend/test_core_scenario.py | M3 | Partly (prototype) |
| FR-21 | Must | AT-21 | API integration | tests/backend/tournaments | M3 | Planned |
| FR-22 | Must | AT-22 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-23 | Must | AT-23 | API integration | tests/backend/tournaments | M3 | Planned |
| FR-24 | Must | AT-24 | Unit | tests/backend/matchmaking/test_doubles.py | M4 | Planned |
| FR-25 | Must | AT-25 | Unit | tests/backend/matchmaking/test_swiss.py | M4 | Passed (prototype) |
| FR-26 | Must | AT-26 | API integration | tests/backend/tournaments | M3 | Planned |
| FR-27 | Must | AT-27 | API integration | tests/backend/test_core_scenario.py, tests/backend/test_score_rules.py | M3 | Passed (prototype) |
| FR-28 | Must | AT-28 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-29 | Must | AT-29 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-30 | Must | AT-30 | Unit, API integration | tests/backend/rating/test_apply_result.py, tests/backend/test_concurrency.py | M4 | Passed (prototype) |
| FR-31 | Must | AT-31 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-32 | Must | AT-32 | API integration | tests/backend/tournaments | M3 | Planned |
| FR-33 | Must | AT-33 | Unit | tests/backend/rating | M4 | Planned |
| FR-34 | Must | AT-34 | API integration | tests/backend/auth | M3 | Planned |
| FR-35 | Should | AT-35 | API integration | tests/backend/auth | M5 | Planned |
| FR-36 | Should | AT-36 | API integration | tests/backend/auth | M5 | Planned |
| FR-37 | Must | AT-37 | API integration | tests/backend/users | M3 | Planned |
| FR-38 | Should | AT-38 | Unit | tests/backend/matchmaking/test_swiss.py | M4 | Planned |
| FR-39 | Should | AT-39 | API integration | tests/backend/tournaments | M5 | Planned |
| FR-40 | Should | AT-40 | API integration | tests/backend/results | M5 | Planned |
| FR-41 | Must | AT-41 | API integration | tests/backend/test_core_scenario.py | M3 | Passed (prototype) |
| FR-42 | Must | AT-42 | API integration | tests/backend/results | M3 | Planned |
| FR-43 | Could | AT-43 | API integration | tests/backend/results | M6 | Planned |
| FR-44 | Could | AT-44 | End-to-end (app + API) | mobile deep link | M6 | Planned |
| FR-45 | Must | AT-45 | API integration | tests/backend/matchmaking/test_invitations.py | M4 | Planned |

## Non-functional requirements

| Requirement | Priority | Acceptance test | Test level | Location | Milestone | Status |
|---|---|---|---|---|---|---|
| NFR-01 | Must | AT-N01 | Load test | tests/load | M5 | Planned |
| NFR-02 | Must | AT-N02 | Load test | tests/load | M5 | Planned |
| NFR-03 | Should | AT-N03 | Manual | mobile, delayed-server check | M5 | Planned |
| NFR-04 | Must | AT-N04 | API integration | tests/backend/security | M3 | Planned |
| NFR-05 | Must | AT-N05 | Review, API integration | TLS config, repository secret scan | M5 | Planned |
| NFR-06 | Must | AT-N06 | API integration | tests/backend/security | M3 | Planned |
| NFR-07 | Must | AT-N07 | Review | registration and profile forms | M3 | Planned |
| NFR-08 | Must | AT-N08 | API integration | tests/backend/security | M4 | Planned |
| NFR-09 | Must | AT-N09 | Review | privacy notice, registration flow | M3 | Planned |
| NFR-10 | Must | AT-N10 | Usability test | docs/testing usability protocol | M5 | Planned |
| NFR-11 | Must | AT-N11 | Usability test | docs/testing usability protocol | M5 | Planned |
| NFR-12 | Should | AT-N12 | Manual | Android and iOS device check | M5 | Planned |
| NFR-13 | Must | AT-N13 | API integration | tests/backend/rating/test_apply_result.py, tests/backend/test_concurrency.py | M4 | Passed (prototype) |
| NFR-14 | Must | AT-N14 | End-to-end (app + API) | network-failure injection | M5 | Planned |
| NFR-15 | Should | AT-N15 | Manual | backup restore rehearsal | M5 | Planned |
| NFR-16 | Must | AT-N16 | Review | README setup check by both members | M5 | Planned |
| NFR-17 | Must | AT-N17 | Review | CI test run record | M5 | Planned |
| NFR-18 | Should | AT-N18 | Load test | tests/load | M5 | Planned |
| NFR-19 | Must | AT-N19 | API integration | tests/backend/auth | M3 | Planned |
| NFR-20 | Must | AT-N20 | Manual | device storage inspection | M5 | Planned |
| NFR-21 | Must | AT-N21 | API integration | tests/backend/auth | M3 | Planned |
| NFR-22 | Should | AT-N22 | API integration | tests/backend/matchmaking | M4 | Planned |

## Coverage summary

- Requirements covered: 67 of 67 (45 FR, 22 NFR); every requirement has exactly one acceptance test ID.
- Must requirements: 45; Should: 17; Could: 5. All 45 Must requirements have a test planned in milestones M3 to M5.
- Tests by primary level: API integration 39, Unit 8, Manual 6, Review 5, End-to-end (app + API) 4, Load test 3, Usability test 2.
- Passing automated tests in the backend prototype (49 tests, two of them only on PostgreSQL, December 2026): FR-02, FR-03, FR-19, FR-22, FR-25, FR-27 to FR-31, FR-41, NFR-13. Partly: FR-20 (publishing and the tournament list work; date, place and other required details are not stored yet). Match scheduling (FR-26) is not implemented.

## Link to the backlog

Each YouTrack issue that implements a requirement names the requirement ID in its description, and its pull request lists the acceptance test IDs it adds. A requirement is considered done when its acceptance test has status Passed in the evaluation report (success criterion SC-9 in `docs/proposal/project-proposal.md`).
