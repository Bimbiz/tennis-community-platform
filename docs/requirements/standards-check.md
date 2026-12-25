# Standards Check

**Project:** Amateur Tennis Community Platform  
**Task:** ATC-36 (PA2)  
**Status:** v1.0, December 2026. The list of national requirements still has to be confirmed by the supervisor; her feedback of 25 December 2026 does not mention it.

## 1. Purpose and approach

This document checks how the project's requirements and architecture description follow two international standards and which national (Kazakhstan) requirements apply. We do not copy the standards. For each one we state which clauses we apply, how we checked them, what we found and what we changed. Where a part of a standard does not fit a two-person student project, we say so and give the reason.

| Standard or regulation | What it covers | Applied to |
|---|---|---|
| ISO/IEC/IEEE 29148:2018, Systems and software engineering - Life cycle processes - Requirements engineering | Characteristics of good requirements and requirement sets; content of a software requirements specification (SRS) | `docs/requirements/` |
| ISO/IEC/IEEE 42010:2022, Software, systems and enterprise - Architecture description | Stakeholders, concerns, viewpoints, views, correspondences and rationale in an architecture description | `docs/architecture/`, ADRs |
| Law of the Republic of Kazakhstan No. 94-V "On Personal Data and Their Protection" (21 May 2013, as amended in 2026) | Consent, purpose limitation, storage location, deletion and protection of personal data | Accounts, profiles, location, match history |

## 2. ISO/IEC/IEEE 29148: requirements

### 2.1 Characteristics of individual requirements

The standard lists the characteristics a single requirement should have: necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct and conforming. We checked a sample of ten requirements that cover all modules and all three priorities.

| Requirement | Necessary (traced to a source) | Unambiguous | Singular | Verifiable (acceptance test) | Finding and action |
|---|---|---|---|---|---|
| FR-02 rating update after a confirmed match | Yes, F2 to F5 | Yes | Yes | AT-02, unit test | None |
| FR-05 search by level range | Yes, F1, F6 | Yes | Yes | AT-05 | None |
| FR-12 short onboarding | Yes, F12, F13 | Yes, essential fields are listed | Yes | AT-12, manual | None |
| FR-25 Swiss-style rounds | Yes, project proposal | Yes, 7, 8, 9 and 12 participants named | Yes | AT-25, unit test | None |
| FR-28 confirmation or dispute rights | Yes, FR-03 | Yes | No: allowed and forbidden actors in one statement | AT-28 | Kept as one requirement because the acceptance test checks both sides of one permission rule; test cases are listed separately in AT-28 |
| FR-29 dispute resolution | Yes, UC-21 | Yes | No: resolution and its rating effect combined | AT-29 | Rating effect is also covered by FR-30 and NFR-13; noted for the next revision |
| FR-34 account creation | Yes, UC-01 | Yes | No: email, password policy, consent and hashing in one statement | AT-34 | Split into separate test cases in AT-34; candidate for splitting in the next SRS revision |
| NFR-01 read performance | Yes | Yes, 95%, 1.5 s, 30 users, 10 min | Yes | AT-N01, load test | None |
| NFR-10 usability of registration | Yes, F12 | Yes, 5 participants, 4 must succeed | Yes | AT-N10 | None |
| NFR-19 token lifetime and revocation | Yes, FR-17 | Yes, 30 minutes, 401 after sign-out | Yes | AT-N19 | None |

**Result.** All ten sampled requirements are traced to a source, unambiguous and verifiable. Three (FR-28, FR-29, FR-34) combine several conditions, which the standard advises against. We kept their IDs stable for traceability and split them into separate test cases instead; they are marked for splitting in the next SRS revision.

### 2.2 Characteristics of the requirement set

| Characteristic | How we checked it | Result |
|---|---|---|
| Complete | Checked that every use case (UC-01 to UC-23) is referenced by at least one FR and every verified interview finding by at least one FR | UC-06 (find opponent or partner) was covered by FR-05 to FR-08 in content but not referenced; references added. Organizer-side needs are covered by use cases but not yet by interviews (known limitation) |
| Consistent | Searched for contradicting statements on ratings and result confirmation; FR-03, FR-27 to FR-30 and NFR-13 now use the same rule (only confirmed or resolved results change ratings) | Met after the October revision |
| Feasible | Must scope compared with the effort estimate in `docs/project-management/effort-estimate-and-sprint-plan.md` | Met with the fallbacks in the risk register |
| Comprehensible | Each requirement has one wording in its source file; the priority matrix only adds acceptance checks | Met |
| Able to be validated | Each requirement has an acceptance test ID in `traceability-matrix.md` | Met |

### 2.3 SRS content

29148 gives an example SRS outline. We map our documents to it instead of producing one large document:

| 29148 SRS item | Our document |
|---|---|
| Purpose, scope, product overview | `docs/proposal/project-proposal.md`, `docs/proposal/project-charter.md` |
| Stakeholders and user characteristics | Charter (stakeholders), `interview-findings-requirements.md` |
| Functional requirements | `interview-findings-requirements.md` (FR-01 to FR-15), `functional-requirements-addition.md` (FR-16 to FR-45) |
| Quality (non-functional) requirements | `non-functional-requirements.md` (NFR-01 to NFR-22) |
| Priorities and verification | `requirement-priorities-and-acceptance-criteria.md`, `traceability-matrix.md` |
| Design constraints, assumptions and dependencies | Proposal (constraints), `project-risks-and-dependencies.md` |

**Not applied.** The standard's stakeholder requirements specification and system requirements specification as separate documents are not produced: for a two-person project with one system they would repeat the SRS.

## 3. ISO/IEC/IEEE 42010: architecture description

42010 asks an architecture description to identify stakeholders and their concerns, choose viewpoints that address those concerns, provide views, record correspondences between elements, and give the rationale for decisions.

| 42010 element | In our project |
|---|---|
| Stakeholders | Players, tournament organizers, development team, supervisor and assessors |
| Concerns | Rating integrity (a result changes ratings exactly once); privacy of location and contact data; response time; correct Swiss pairing; ease of first use; feasibility for two developers |
| Viewpoints and views | Context view (System Context Diagram), functional view (Use Case Diagram), logical/component view (Component Diagram), information view (ER diagram), behaviour views (sequence diagram for result confirmation, state diagrams for match and tournament), deployment view (deployment diagram) |
| Correspondences | Requirement to test (`traceability-matrix.md`); use case to requirement (UC references in the priority matrix); component to requirement ("Acceptance criteria check" section of the Component Diagram) |
| Rationale | Architecture decision records in `docs/architecture/adr/` |

| Concern | Addressed by view | Stakeholder |
|---|---|---|
| Rating integrity | Sequence diagram (result confirmation), match state diagram, ADR on the modular monolith | Players, assessors |
| Privacy | Context view (external services), ER view (which tables hold personal data), deployment view (where data is stored) | Players |
| Response time | Deployment view, component view | Players |
| Correct pairing | Component view (Matchmaking module), PoC tests | Organizers |
| Feasibility | Component view, ADRs, effort estimate | Team, supervisor |

**Result and actions.** Before PA2 the context, use case and component views existed only as images. In PA2 the use case and component diagrams get editable Mermaid sources (ATC-39), the state and deployment views are added (ATC-40), the ER, sequence and context diagrams follow in ATC-46, and the ADRs give the rationale (ATC-45).

**Not applied.** We do not define formal architecture frameworks or model kinds; the standard does not require them, and they would add no value at this scale.

## 4. National requirements (Republic of Kazakhstan)

The project will store personal data of Kazakhstan residents (name, email, area, level, match history and, optionally, approximate location). The main applicable act is Law No. 94-V "On Personal Data and Their Protection". Amendments that entered into force in 2026 added specific consent and objection requirements for automated processing and new registers kept by the authorized body. This list still has to be confirmed by the supervisor.

| Legal requirement | Why it applies | How the design meets it | Linked requirement |
|---|---|---|---|
| Processing requires a legal basis, normally the data subject's consent | Accounts and profiles | Registration cannot be completed without accepting the privacy notice | FR-34, NFR-09 |
| Data are collected only for a stated purpose and kept only as long as needed | Profiles, match history | Only essential onboarding fields are mandatory; account deletion removes the profile | FR-12, NFR-07, FR-37 |
| Personal data are stored in databases located in Kazakhstan (Article 12) | Production database and backups | The production database, its backups and logs with personal data will be hosted in a Kazakhstan data centre; this is a hosting constraint for the open hosting decision | New constraint for ADR on hosting; NFR-15 |
| Automated processing: specific consent and the right to object (2026 amendments) | Ratings and pairing suggestions are calculated automatically | The privacy notice will explain automatic rating and matching and describe an objection route; ratings are not used for decisions with legal effect | NFR-09, FR-01, FR-02 |
| Protection measures against unauthorized access | All stored personal data | Hashed passwords, short-lived revocable tokens, role checks, HTTPS | NFR-04, NFR-05, NFR-19 to NFR-21 |
| Location and contact data are not disclosed without permission | Optional location sharing | Location shown only in coarse distance bands; contacts hidden by default | NFR-08, NFR-22 |

**Open points for the supervisor:** whether the project must be entered in the register of personal data processors before a public pilot, and whether a pilot with a small group of club members can use a non-Kazakhstan development server if no real personal data are stored there.

## 5. Changes made after this check

1. Hosting constraint added: production data must be stored in Kazakhstan (to be recorded in the hosting ADR).
2. To do: the privacy notice (NFR-09) has to explain automatic rating and matching and give an objection route. This is added when the notice text is written in milestone 3.
3. FR-28, FR-29 and FR-34 marked for splitting into singular requirements in the next SRS revision.
4. UC-06 references added to FR-05 to FR-08 in the priority matrix.
5. Editable diagram sources and the missing views: tasks ATC-39, ATC-40 and ATC-46.

## References

[1] ISO/IEC/IEEE 29148:2018, Systems and software engineering - Life cycle processes - Requirements engineering. Geneva: ISO, 2018.

[2] ISO/IEC/IEEE 42010:2022, Software, systems and enterprise - Architecture description. Geneva: ISO, 2022.

[3] Law of the Republic of Kazakhstan No. 94-V "On Personal Data and Their Protection," 21 May 2013, as amended. [Online]. Available: https://adilet.zan.kz/rus/docs/Z1300000094
