# Feedback Record

**Task:** ATC-42 (PA2)  
Feedback from the supervisor and from the first pre-defence commission, and how each comment was addressed. Statuses: Done, In progress, Planned, Not applicable.

## 1. Supervisor feedback on the PA1 version (25 December 2026)

Supervisor: Zhibek Sarsenova. Requested on 25 December 2026 for the repository at tag `pa1`; received the same day. Original wording (Russian):

> 1. Исправьте метрику в обзоре литературы (источник [8]): 73,9% и 70,4% - это AUC, а не точность прогнозов. То же нужно поправить в таблице анализа и в отчёте PA1.
> 2. Опишите, как вы отбирали источники, и добавьте работы о швейцарской системе.
> 3. Пересмотрите план оценки рейтинга: одного пилотного турнира для ответа на исследовательский вопрос не хватит. Найдите архив матчей или сформулируйте вопрос как пилотный.
> 4. Проведите 2-3 интервью с организаторами турниров.
> 5. Обновите сроки: ER-диаграммы и спецификации API, запланированных на ноябрь, в репозитории пока нет.
> 6. Приведите диаграммы и прототип в соответствие с требованиями и продумайте, как игрок свяжется с найденным соперником.

| No. | Comment (summary) | Action taken | Where | Status |
|---|---|---|---|---|
| S1 | The 73.9% and 70.4% figures in source [8] are AUC, not prediction accuracy; fix in the review, the analysis table and the PA1 report | Checked against the article: the values are areas under the ROC curve (the article calls them "classification accuracy"). Corrected in the analysis table and the PA1 report; corrected wording for the review given in the addendum; AUC added to our own evaluation metrics so results are comparable with [8] | `docs/literature-review/literature-analysis-table.xlsx`, `docs/pa1/PA1_Report.docx`, `docs/literature-review/search-method-and-swiss-system.md`, verification plan section 4.3 | Done (review PDF to be regenerated) |
| S2 | Describe how sources were selected; add works on the Swiss system | Search method written down: tools (Google Scholar; ChatGPT and Claude for keyword and candidate suggestions, every reference checked by DOI or URL), search terms, inclusion and exclusion criteria, and the limitation that screening counts were not logged. Three Swiss-system studies added with their implications for the pairing module | `docs/literature-review/search-method-and-swiss-system.md`, `docs/literature-review/literature-analysis-table.xlsx` (section 4) | Done |
| S3 | One pilot tournament cannot answer the research question; find a match archive or frame the question as a pilot | Evaluation split into two studies: an archival study on public match data (junior and collegiate results with UTR and WTN; lower-level professional results) that answers RQ1 with held-out metrics, and an exploratory amateur pilot (RQ2) reported descriptively | Verification plan section 4.1 and 4.2; proposal section 13; SC-5 | Done (dataset licences to be checked before use) |
| S4 | Interview 2 or 3 tournament organizers | Planned as ATC-56 (task E6 in the plan), due 17 January 2027. If no organizers can be reached by then, the attempts are documented and the interviews move to the pilot in milestone 5, where organizers take part | `docs/project-management/effort-estimate-and-sprint-plan.md` | Planned |
| S5 | Update the schedule: the ER diagram and API specification planned for November are missing | Milestone 2 marked as delayed; schedule rebuilt from 28 December 2026 with effort estimates; ER diagram moved to PA2 (ATC-46), OpenAPI specification to S1 and S2 | `docs/project-management/project-milestones.md`, `effort-estimate-and-sprint-plan.md` | Done (schedule, ER diagram); OpenAPI specification due 24 January 2027 (ATC-62) |
| S6 | Make diagrams and prototype consistent with the requirements; decide how a player contacts an opponent found through search | New requirement FR-45: invitation to play with accept or decline; contact details shown only after acceptance (keeps NFR-08). Use case UC-23 added; use case and component diagrams redrawn as editable sources (SVG and Mermaid) including FR-45; prototype screen specification for search, player card, invitation, invitations list and accepted invitation; found that `Find Player.png` was a duplicate of another screen | `functional-requirements-addition.md`, priority matrix, `traceability-matrix.md`, `docs/architecture/`, `docs/prototype/prototype.md` | Done; new screens added in ATC-43, the remaining screens are in ATC-59 |

## 2. Commission feedback on the first pre-defence (October 2026, release `prob-period-1`)

> "This is one of the most thorough submissions: a 31-page report with three interviews, a review of 21 publications, 44 functional and 22 non-functional requirements with acceptance criteria, a ten-screen Figma prototype, and a clean PR workflow where each member reviewed and merged the other's work. The report repeatedly refers to the tag pre-defense-1, while the submitted version is prob-period-1, so the names must be made consistent. Evidence of relevance covers only players; organizers, a key user group, have not been interviewed, interview consent is not recorded, and the prototype still lacks opponent search, result confirmation and organizer screens. For the next stage, record the supervisor's feedback, commit the editable diagram sources, finalize the open technology decisions (rating parameters, ORM, state management, hosting), and start the database/OpenAPI design and setup of Docker and CI."

| No. | Comment | Action taken | Status |
|---|---|---|---|
| C1 | Tag name in the report differed from the submitted tag | PA1 used one tag name (`pa1`) throughout; PA2 uses `pa2` | Done |
| C2 | Organizers not interviewed | See S4 | Planned |
| C3 | Interview consent not recorded | Participants gave verbal consent; a consent statement still has to be added to `docs/requirements/tennis-interviews.md` | Planned |
| C4 | Prototype lacks opponent search, result confirmation and organizer screens | Opponent search, invitation, confirmation by the opponent and dispute resolution by the organizer added in ATC-43. Organizer screens for creating and managing a tournament follow in sprint S1 (ATC-59) | In progress |
| C5 | Record the supervisor's feedback | `docs/requirements/Supervisor's review.md` (October 2026) and section 1 of this file | Done |
| C6 | Commit editable diagram sources | Editable sources committed for all diagrams: use case (SVG); context, component, state, deployment, ER and sequence (Mermaid) | Done |
| C7 | Finalize open technology decisions | Six architecture decision records (ATC-45): four accepted; the ORM and the hosting provider are proposed. The state management library is decided in sprint S1 (ATC-60) | In progress |
| C8 | Start database/OpenAPI design, Docker and CI | CI runs the tests on every pull request (ATC-49); ER diagram finished (ATC-46); Docker setup (ATC-61) and OpenAPI specification (ATC-62) in sprints S1 and S2 | In progress |
