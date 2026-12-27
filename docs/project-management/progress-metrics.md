# Progress Metrics

**Task:** ATC-54 (MTR)  
**Data:** YouTrack export of 27 December 2026, 14:45 (69 issues), and the Git history of `main`. The numbers in sections 1 and 2 are printed by `scripts/progress_metrics.py`.

## 1. Velocity

| Period | Weeks | Issues closed | Per week |
|---|---|---|---|
| 12 October to 1 November 2026 (first pre-defence) | 3 | 25 | 8.3 |
| 2 November to 13 December 2026 | 6 | 0 | 0 |
| 14 to 20 December 2026 (PA1) | 1 | 7 | 7 |
| 21 to 27 December 2026 (PA2 and MTR) | 1 | 17, and 5 MTR issues still open at the time of the export | 17 |
| **All 11 weeks** | 11 | 49 | 4.5 |

Velocity is counted in issues, because the issues had no size estimates. Issues differ in size, so the numbers show the rhythm of the work and not the amount of it. For the same reason we do not use 17 issues per week as a forecast: most of them were documents prepared in two days with the help of AI. From sprint S1 velocity is counted in estimated hours of finished tasks.

## 2. Burndown

![Open issues over time](burndown.png)

The chart shows the issues that were due by 27 December. The backlog of the next sprints (15 issues with later or no due dates) is left out, because it would hide the progress of the current work.

All work was done in three short periods before a deadline. Of the 48 closed issues with a due date, 40 were closed on time. The other 8 are all from October and were 1 to 3 days late.

**Why nothing moved from November to mid-December.** Both members were busy with other courses of the trimester and then had the holidays. Milestone 2 was planned for November, but it was never split into issues on the board. That is why the chart shows zero open issues instead of a delay, and why we noticed the delay late.

**What we changed.** The remaining work is planned in two-week sprints with owners and due dates (`effort-estimate-and-sprint-plan.md`), and every planned task has an issue before the sprint starts.

## 3. Schedule variance

Measured in estimated hours: SV = EV - PV. The estimates come from `effort-estimate-and-sprint-plan.md`.

**Planned value (PV)** follows the original milestone dates: milestone 2 (56.1 h) finished in November, milestone 3 (148.8 h) spread evenly over the 77 days from 1 December 2026 to 15 February 2027. On 27 December this is 56.1 + 148.8 x 27 / 77 = 108.3 h.

**Earned value (EV)** counts only work merged into `main`:

- 100%: the task is finished;
- 50%: a usable part is merged, and at least half of the task or of its linked requirements is covered;
- 25%: a usable part is merged, but less than half is covered;
- 0%: not started, or nothing is merged.

| Task | Estimate (h) | Earned | EV (h) | Basis |
|---|---|---|---|---|
| E1 Schema with migrations | 10.3 | 50% | 5.2 | ER diagram and models; no migrations |
| E2 OpenAPI and mock server | 12.7 | 0% | 0 | FastAPI generates a description of the prototype API, but the specification of all main flows is not written |
| E3 Figma screens | 12.3 | 50% | 6.2 | New screens of ATC-43; the rest is ATC-59 |
| E4 Decision records | 6.3 | 25% | 1.6 | ORM and hosting are only proposed, state management is open |
| E5 Docker and CI | 8.3 | 50% | 4.2 | CI works; the Docker files are not tested |
| E6 Organizer interviews | 6.2 | 0% | 0 | Due on 17 January |
| E7 Sign-in and profiles, backend | 24.7 | 0% | 0 | The prototype has no sign-in |
| E8 Tournaments, backend | 24.7 | 25% | 6.2 | FR-19 and FR-22, partly FR-20; no doubles |
| E9 Rounds and standings | 18.7 | 50% | 9.4 | FR-25 and FR-31; no schedule (FR-26) |
| E10 Results and disputes | 20.7 | 50% | 10.4 | FR-03, FR-27 to FR-29 and FR-41 at prototype level |
| E11 App structure, sign-in, profile | 25.0 | 25% | 6.3 | Structure, navigation, API client, simple profile; no sign-in |
| E12 App: tournaments and results | 35.0 | 25% | 8.8 | FR-22, FR-27 and FR-28 of seven requirements |
| E13 Rating module | 16.7 | 50% | 8.4 | Proof of concept used by the backend; parameters are not tuned |
| **Total** | | | **66.2** | sum of unrounded values |

| Date | PV | EV | SV | EV / PV |
|---|---|---|---|---|
| 25 December 2026 | 104.4 h | 0 h | -104.4 h | 0 |
| 27 December 2026, tag `mtr` | 108.3 h | 66.2 h | -42.0 h | 0.61 |

The value for the tag `mtr` includes ATC-52 and ATC-53, so it is valid only when both are merged. The percentages are our judgement by the rule above, not a measurement. EV shows how much planned work is covered, not how many hours we worked. The prototype code still has to be extended, reviewed and partly rewritten, so 42 hours is an optimistic view of the delay.

The new plan starts on 28 December 2026. From sprint S1 the variance is measured against it.

## 4. Cost variance

CV = EV - AC, where AC is the actual cost in hours.

**Before 25 December 2026 the cost variance cannot be calculated.** We did not log hours, and milestone 1 had no hour estimate to compare with. We do not give a number, because it would be a guess. What was recorded is the number of days with a commit or a closed issue. It is a lower bound of the working days and says nothing about hours:

| Period | Timur | Arlan |
|---|---|---|
| October 2026 | 11 days | 6 days |
| 15 to 19 December 2026 (PA1) | 3 days | 1 day |

**For PA2 and MTR** the budget was drafted on 25 December. Here EV is the budget of the finished issues.

| Issue | Owner | Budget (h) |
|---|---|---|
| ATC-35 to ATC-42: review and correct the PA2 documents | Timur | 4 |
| ATC-43 Figma screens | Timur | 5 |
| ATC-48 Backlog | Timur | 1 |
| ATC-49 CI | Timur | 1 |
| ATC-53 Mobile screens | Timur | 5 |
| ATC-54 Progress metrics | Timur | 1 |
| ATC-50, ATC-55 Reports | Timur | 5 |
| ATC-52 Backend (planned for Arlan) | Timur | 5 |
| **Timur** | | **27** |
| ATC-44 Proof of concept | Arlan | 3 |
| ATC-45 ADRs | Arlan | 2 |
| ATC-46 Diagrams | Arlan | 2 |
| ATC-47 Risk register | Arlan | 2 |
| **Arlan** | | **9** |

| Member | EV | AC | CV |
|---|---|---|---|
| Timur | 27 h | about 20 to 40 h | from +7 to -13 h |
| Arlan | 9 h | about 16 h | about -7 h |

The hours were not logged for each issue, so each member estimated his total from memory on 27 December. Arlan's tasks took more time than planned. Timur's range is too wide for a strong conclusion. From sprint S1 hours are logged for every issue. The hours are the time of the team members. Code and documents drafted with an AI assistant take fewer hours to produce, so the owner also counts the time spent on checking, testing and understanding them. AI use is described in `docs/ai-use-statement.md`.

Nothing was bought only for the project. Timur's paid AI subscriptions are also used for other purposes, so they are not counted as a project cost.
