# Verification and Evaluation Plan

**Project:** Amateur Tennis Community Platform  
**Task:** ATC-17  
**Status:** v0.3 — reviewed for Capstone PA1, December 2026 — plan only; no evaluation results collected. Success criteria derived from this plan are in `docs/proposal/project-proposal.md` section 12.

## 1. Purpose and source documents

This plan describes how the team will verify functional and non-functional requirements and evaluate whether dynamic ratings and skill-based matching help amateur tennis players. It does not claim the application has been built or tested.

Requirement identifiers refer to `interview-findings-requirements.md` (FR-01–FR-15), `functional-requirements-addition.md` (FR-16–FR-44), and `non-functional-requirements.md` (NFR-01–NFR-22). The `requirement-priorities-and-acceptance-criteria.md` document supplies the agreed draft acceptance checks. Priorities and original wording are not modified here. F1–F15 below refer to interview findings, not functional requirements.

## 2. Functional verification

| Requirements | Proposed method | Observable acceptance evidence |
|---|---|---|
| FR-12, FR-16–FR-18, FR-33–FR-37 | End-to-end registration with privacy consent, duplicate-email rejection, valid/invalid login, logout with token replay, password reset, email verification, edit own/other profile, initial self-assessment and account deletion tests. | Eligible operations succeed; unauthorized edits, invalid credentials and replayed tokens fail; starting assessment is visibly distinguished from calculated rating; a deleted account cannot sign in and appears as "Deleted player" to others. FR-35 and FR-36 are Should. |
| FR-01–FR-04, FR-30 | Rating unit tests with known match outcomes (including Glickman's Glicko-2 example), confirmation state integration tests and duplicate-request tests. | The selected documented rating method produces reproducible values; unconfirmed results do not change ratings; a confirmed result updates ratings at most once. FR-04 is Should. |
| FR-05–FR-08 | Search over fixture users with varied ratings; optional availability/location tests; doubles suggestion tests. | Level filters return matching players or a clear empty state. Optional Should features follow their ATC-12 checks if implemented. |
| FR-19–FR-22, FR-32, FR-38–FR-39 | End-to-end tournament publication, browsing, registration, duplicate/eligibility rejection, closing registration, withdrawal, editing/cancelling and organizer authorization tests. | Correct tournaments appear; authorized organizers manage registration; closed or duplicate entries are rejected; withdrawn players are not paired again. FR-38 and FR-39 are Should. |
| FR-23–FR-24 | Doubles team invitation and automated pairing tests with odd/even numbers, existing teams and duplicate attempts. | Premade teams require both players' consent; each player appears in at most one team; unpaired remainder is reported. |
| FR-25–FR-26, FR-31 | Generate Swiss-style rounds for test tournaments of 7, 8, 9 and 12 participants; inspect participants, rounds, byes, schedule updates and final standings. | Rounds follow the Swiss rules in FR-25 (rating seeding, points then rating, no repeats, one bye per round to the lowest-ranked participant without one); schedule and standings are displayed accurately. |
| FR-03, FR-27–FR-29, FR-41–FR-42 | Submit scores, confirm or dispute as authorized opponent, reject unrelated users, the submitter's partner and the organizer acting for others, record organizer resolution (corrected score or void), and inspect the audit trail. | Pending scores do not affect ratings; confirmation/dispute states and permissions work; a resolved score changes ratings exactly once and a void match none; an organizer who played in the match can only void it; every step appears in the audit trail. |
| FR-09–FR-11, FR-13–FR-15, FR-40, FR-43–FR-44 | Manual and automated checks for any delivered Should/Could features (tournament information, in-app notifications, history and statistics, divisions, court availability, streamlined registration, casual matches, shared links). | Each delivered feature satisfies its ATC-12 acceptance check; deferred features remain explicitly marked deferred, not passed. |

**Evidence traceability:** F1–F5 support rating and self-assessment requirements; F6 and F9–F11 support opponent search and matching; F7–F8 support tournament visibility; F12 supports simple onboarding. These references originate in `interview-findings-requirements.md`. Organizer-oriented requirements mainly originate in the Project Proposal and Use Case Diagram, and the result-integrity requirements (FR-36, FR-41, FR-42) in Risk 14 of the risk register: the three completed interviews were with players, not organizers.

## 3. Non-functional verification

| NFR IDs | Measurement / test conditions | Proposed acceptance criteria |
|---|---|---|
| NFR-01 | API load test of profile, tournament listing and match history reads; 30 concurrent simulated users for 10 minutes. | ≥95% of successful requests complete within 1.5 seconds. |
| NFR-02 | API load test of registration, result confirmation and rating operations at the same concurrency/duration. | ≥95% of successful operations complete within 3 seconds; failures reported separately. |
| NFR-03 | Simulate delayed responses while observing mobile screens. | Progress feedback visible within 1 second (Should). |
| NFR-04–NFR-06, NFR-19–NFR-21 | API authorization and invalid-input tests; inspect TLS, credential storage, logs and tracked repository files; replay confirmation requests; replay tokens after sign-out and password reset; inspect on-device storage; repeated failed sign-ins. | Protected actions reject unauthorized users; no plaintext stored passwords or committed secrets; duplicates do not change ratings twice; old tokens are rejected; tokens only in secure storage; sign-in is blocked after repeated failures. |
| NFR-07–NFR-09, NFR-22 | Audit mandatory/optional profile fields; inspect contact/location visibility, distance bands and the privacy notice. | Only justified fields are mandatory; private information is hidden by default; registration requires accepting the privacy notice; distances appear only in bands (NFR-22 is Should). |
| NFR-10–NFR-11 | Moderated usability test with at least five participants: registration and skill assessment; find a tournament; locate the next match. | At least four of five finish each required task without assistance; times and errors recorded. |
| NFR-12 | Screen inspection on at least one Android and one iOS device/simulator at up to 200% text size. | Core tasks remain usable (Should). |
| NFR-13–NFR-14 | Inject connection/transaction failures during registration and result confirmation; retry and inspect persisted state. | No partial rating updates or false success messages; input loss is handled visibly. |
| NFR-15 | Restore test database backup and compare expected data. | Representative users, tournaments, results and ratings recover consistently (Should). |
| NFR-16–NFR-17 | Both team members follow setup instructions and run automated tests for rating, tournament rules and permissions. | Setup reproducible; relevant regression tests execute with recorded outcomes. |
| NFR-18 | Mixed-operation load test with 30 concurrent simulated users over 10 minutes. | ≥99% successful valid requests without critical corruption (Should). |

All numerical limits are existing **proposed NFR thresholds**, not achieved metrics. Before testing, document backend hardware/CPU/RAM, database, dataset size, deployment, mobile devices, network, tools, software version/commit and workload mix.

## 4. Rating evaluation: self-assessment baseline, Elo and Glicko-2

### 4.1 Study design (revised after the supervisor's feedback, December 2026)

One pilot tournament gives too few matches to answer the research question: an 8 to 12 player Swiss tournament produces about 15 to 30 matches, far too few for held-out prediction metrics. The evaluation is therefore split into two studies with different roles.

| | Study A: archival evaluation (main) | Study B: amateur pilot (exploratory) |
|---|---|---|
| Question | RQ1: Do Elo and Glicko-2 predict match outcomes in lower-level competitive tennis more accurately than a static starting-level baseline, and how close do they come to established ratings (UTR, WTN)? | RQ2: In an amateur community, how do players' self-assessed levels compare with the levels Elo and Glicko-2 assign after a small number of matches, and is the rating workflow feasible? |
| Data | Public match archives, sorted chronologically (see 4.2) | Consented, anonymised results from the pilot tournament(s) in the app |
| Size | Thousands of matches | About 15 to 60 matches |
| Analysis | Held-out metrics with confidence intervals (4.3) | Descriptive only: agreement between self-assessed and calculated levels, cases of large disagreement, user feedback on the displayed level |
| Claims allowed | Which method predicts better on this archive | No claim that one method is better; findings guide tuning and future work |

The original research question (do Elo and Glicko-2 estimate amateur players' level more accurately than their self-assessed levels?) is kept as the long-term question. Within the project it is answered in two steps: Study A tests the algorithms on enough data, Study B checks them on amateurs as a pilot. Limitation: Study A data come from junior, collegiate and lower-level professional players, not amateurs, so its results transfer to the target users only partly.

### 4.2 Approaches and data

**Approaches compared**

1. **Static starting-level baseline.** Study A: each player's first available level (first rating in the archive, or a constant prior for new players) held fixed. Study B: the self-assessed level from onboarding, held fixed. This is the baseline the research question refers to.
2. **Established ratings (Study A only).** UTR and WTN values recorded before each match, where the dataset contains them. They are an external reference, not a method we implement.
3. **Elo.** Updated only from earlier matches; K-factor and initialisation fixed on the training window before the test.
4. **Glicko-2.** Rating, rating deviation and volatility; each match processed as its own rating period, with the deviation increased by the time since a player's last match; parameters fixed on the training window.
5. **Organizer-assigned level (Study B, optional).** Only if collected before the matches; otherwise marked unavailable.

**Candidate archives for Study A** (licence and terms checked before use, and recorded in the evaluation report):

| Archive | Content | Why useful | Limitation |
|---|---|---|---|
| Junior and Collegiate Tennis Ratings and Results (Pifer, Mendeley Data, 2025, doi: 10.17632/zg99bnvk3c.2) | Junior and collegiate match results with UTR and WTN ratings before each match | Lets us compare our methods directly with UTR and WTN, the same setting as sources [8] and [10] | Not amateurs; ratings, not full histories |
| Jeff Sackmann tennis_atp and tennis_wta (GitHub, CC BY-NC-SA 4.0) | Decades of results, including ITF futures and lower-level main draws | Long chronological histories for many players, suitable for testing inactivity and cold start | Professional level; non-commercial licence (acceptable for the thesis) |

**Fair comparison rules (both studies)**

- Sort matches chronologically; for each match, predict first, then update the ratings. No method uses future results.
- Tune on a training window, check on a validation window, report on a later held-out test window; all methods are compared on the same test matches.
- Convert categorical levels to win probabilities with a mapping fitted only on training data. NTRP-inspired levels are not official NTRP.
- Evaluate singles first; doubles only after the team-rating method is specified.
- Record match counts, exclusions, parameters, licences and data permissions.

### 4.3 Outcome metrics

| Metric | How measured | Interpretation |
|---|---|---|
| Winner prediction accuracy | Correct predicted winners / evaluated matches, with a predeclared tie rule. | Intuitive, but sensitive to class balance. |
| AUC (area under the ROC curve) | Ranks matches by predicted win probability of a randomly chosen player and measures discrimination across all thresholds. | Allows comparison with published tennis rating studies, which report AUC (for example source [8]); not the same as winner accuracy. |
| Brier score | Mean squared difference between predicted win probability and actual binary result. | Probability error; lower is better. |
| Log loss | Mean negative log likelihood of the actual outcomes; probabilities clipped to a declared epsilon. | Penalizes confident incorrect predictions; lower is better. |
| Calibration | Observed win rate versus mean prediction within predeclared probability bins; include bin counts. | Indicates whether reported probabilities are trustworthy. |
| Cold-start analysis | Repeat metrics for players with few earlier matches (threshold fixed before test). | Tests usefulness for new players. |
| Inactivity analysis | Repeat metrics by time since a player's previous result. | Tests robustness to infrequent play. |
| Matching balance | Distribution of absolute deviations from a 50% pre-match predicted win chance for proposed pairings. | Predicted fairness only; not proof of user satisfaction. |
| Doubles balance (if applicable) | Distribution of rating-derived strength gaps between formed teams under approved doubles rules. | Assesses balanced-team objective; requires documented team-rating method. |
| Robustness to fake results | Change in honest players' ratings after a share of simulated fabricated results is added (Risk 14). | Indicates how much collusion can distort ratings; simulation only. |

Where data allow, report confidence intervals and paired differences using the same held-out matches. If data are too sparse, report descriptive results without claiming that one algorithm is superior.

## 5. Tournament, matchmaking and usability evaluation

**Opponent matching:** use preconstructed player fixtures with different ratings and optional availability/location data to verify that suggested opponents respect eligibility and filters (FR-05–FR-07). During user tests, record whether a user can identify a suitable opponent and how long it takes.

**Doubles formation:** use repeatable scenarios with premade teams, odd solo-player counts and diverse ratings. Check partner consent, absence of duplicate registrations and identification of unmatched players (FR-23/FR-24). Where feasible compare predicted team-rating imbalance with a simple random-pairing baseline using a fixed seed, *without claiming actual competitive balance before matches are played*.

**Tournament workflow:** scripted end-to-end test of organizer publishing → participant registration → team formation → Swiss-style rounds → result submission and opponent confirmation (and one dispute resolved by the organizer) → final standings. Check unauthorized actions and state transitions.

**Usability:** at least five participants attempt onboarding, opponent search, tournament discovery and match lookup. Record completion, assistance, errors and elapsed time. Add organizer feedback if possible: original interviews did not include organizers.

## 6. Measurement evidence and reporting

For every executed test retain: test ID, linked FR/NFR, dataset or fixture, expected outcome, observed outcome, pass/fail/not-run/deferred status, environment, date and software commit. Store automated test outputs, performance logs, anonymized user observations and screenshots in the repository documentation or test folders. Link defects to YouTrack.

The later evaluation report should distinguish: requirements **passed**, **failed**, **not run**, or **deferred**; show measured NFR values and conditions; provide data source, model settings and held-out metrics for each available rating baseline; record shortcomings and unresolved decisions. No test is marked passed solely because a procedure is documented.

## 7. Decisions and limitations

- The first supported competition format is **Swiss-style** (FR-25); its progression test cases use tournaments of 7, 8, 9 and 12 participants.
- **Glicko-2** is the selected rating method and Elo the comparison baseline and fallback. The rating-period approach, initial values and tuning are declared in milestone 4, before the final evaluation.
- Organizer-assigned ratings are a baseline **only if genuinely collected before matches**; the application uses player self-assessment for onboarding, which is the primary baseline.
- Doubles rating/aggregation and displayed skill-band conversion remain **TBD**. Organizer-resolved disputes count towards ratings once (FR-29); void matches do not.
- Initial field evidence consists of three interviews; there were no organizer interviews. Organizer interviews are planned as ATC-56, due 17 January 2027 (see `docs/project-management/effort-estimate-and-sprint-plan.md`).
- The research question is answered in two studies (section 4.1): an archival evaluation on public data and an exploratory amateur pilot. Study A data are not amateur data, which limits how far its results transfer.
- This document is a **future verification and evaluation plan**, not evidence of tests already completed. Measurements, predictive scores and application outcomes **have not yet been collected**.

## 8. Responsibilities and milestones

| Stage | Activity | Responsibility | Evidence |
|---|---|---|---|
| Pre-defence planning | Review acceptance tests, metrics and feasibility; approve baselines and unresolved decisions. | Joint (Timur, Arlan; supervisor review) | Approved plan and requirements traceability. |
| Implementation | Write repeatable tests for API, data integrity, algorithm and mobile workflows. | Arlan: backend/rating; Timur: mobile/UX | Test cases and CI/local test logs. |
| Evaluation | Execute functional, NFR, usability and rating comparisons under recorded conditions. | Joint | Logs, measurements and anonymized observations. |
| Final report | State fulfilled requirements, results, limitations and deviations. | Joint | Final evaluation chapter. |

**PA1 (December 2026):** only this plan and the analysis materials are expected; the table above describes later work, not existing results.

**PA2 (December 2026):** section 4 revised after the supervisor's feedback (two-study design, archival datasets, AUC added as a metric). Acceptance test IDs for all requirements are in `docs/requirements/traceability-matrix.md`.
