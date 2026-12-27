# Amateur Tennis Community Platform

## Project Overview

**Project Title:** Development of a Mobile Application for the Amateur Tennis Community with Automatic Rating Calculation and Matching of Pairs

This diploma project focuses on the design and development of a cross-platform mobile application for amateur tennis players and tournament organizers.

The platform aims to simplify tournament organization, player registration, opponent and partner matching, match result management, and automatic player rating calculation.

## Problem Statement

Amateur tennis players often rely on messaging groups and informal communication to find tournaments, partners, and opponents. These methods may lack structured tournament management, consistent player skill assessment, and automated matchmaking.

The proposed platform aims to address these limitations through centralized tournament management and a rating-based matchmaking system.

## Target Users

- Amateur tennis players
- Tennis tournament organizers
- Local tennis communities and clubs

## Project Team

| Team Member | Group | Responsibility |
|---|---|---|
| Timur Bizinskiy | SE-2412 | Mobile Development, Flutter/Dart |
| Arlan Tulegenov | SE-2429 | Backend Development, Python/FastAPI |

**Academic Supervisor:** Zhibek Sarsenova, Senior Lecturer

## Project Scope

The planned system includes:

- User registration, authentication, and player profiles
- Tournament creation and management
- Singles and Doubles participation formats, Swiss-style system as the first competition system
- Individual and premade-team registration
- Automatic doubles partner formation
- Tournament scheduling and match management
- Match result submission and confirmation
- Internal player rating based on Glicko-2 (Elo as baseline)
- NTRP-inspired displayed player levels
- Player statistics and match history

Additional tournament formats, notification services, and other advanced features are subject to scope prioritization.

Detailed scope and requirements are maintained in the project documentation.

## Technology Stack

| Component | Technology |
|---|---|
| Mobile Application | Flutter, Dart |
| Backend | Python, FastAPI |
| Architecture | Modular Monolith |
| Database | PostgreSQL (selected) |
| API | REST, JSON, OpenAPI |
| Local Storage | Drift / SQLite for the optional offline cache; tokens in platform secure storage (selected) |
| Rating Algorithm | Glicko-2 (selected), Elo as fallback and comparison baseline |
| UI/UX Prototyping | Figma |
| Version Control | Git, GitHub |
| Project Management | YouTrack |

## Project Status

**Current stage:** Capstone Project, midterm review. Submitted versions: Git tags `pa1`, `pa2` and `mtr`.

Completed:

- Project charter, proposal and scope with measurable success criteria and the research question, baseline and metrics
- Three user interviews and an interview findings → requirements analysis
- Critical literature review (21 scientific sources) and literature analysis table
- Comparison of five existing systems on eight criteria and of six technology decisions
- 45 functional and 22 non-functional requirements with priorities, acceptance criteria and one acceptance test ID each
- Context, use case, component, state, deployment, ER and sequence diagrams with editable sources; six architecture decision records
- Clickable Figma prototype with 14 screens
- Proof of concept of the rating module (Glicko-2, Elo) with automated tests that run on every pull request
- Verification and evaluation plan, effort estimate, sprint plan and quantitative risk register

- Midterm prototype of the core scenario: backend and Flutter app for one singles tournament with Swiss rounds, confirmed results and rating updates

Next: sprint S1 (see `docs/project-management/effort-estimate-and-sprint-plan.md`).

## PA2 Deliverables

| PA2 report section | Repository evidence |
|---|---|
| Requirements specification | [`docs/requirements/interview-findings-requirements.md`](<docs/requirements/interview-findings-requirements.md>), [`docs/requirements/functional-requirements-addition.md`](<docs/requirements/functional-requirements-addition.md>), [`docs/requirements/non-functional-requirements.md`](<docs/requirements/non-functional-requirements.md>), [`docs/requirements/requirement-priorities-and-acceptance-criteria.md`](<docs/requirements/requirement-priorities-and-acceptance-criteria.md>), [`docs/requirements/traceability-matrix.md`](<docs/requirements/traceability-matrix.md>) |
| Standards check | [`docs/requirements/standards-check.md`](<docs/requirements/standards-check.md>) |
| Architecture and diagrams | [`docs/architecture/`](<docs/architecture/>) |
| Architecture decisions | [`docs/architecture/adr/README.md`](<docs/architecture/adr/README.md>) |
| Proof of concept and tests | [`src/backend/app/rating/`](<src/backend/app/rating/>), [`tests/backend/`](<tests/backend/>), [`.github/workflows/tests.yml`](<.github/workflows/tests.yml>) |
| Prototype | [`docs/prototype/prototype.md`](<docs/prototype/prototype.md>) |
| Verification and evaluation plan | [`docs/testing/verification-and-evaluation-plan.md`](<docs/testing/verification-and-evaluation-plan.md>) |
| Project plan | [`docs/project-management/effort-estimate-and-sprint-plan.md`](<docs/project-management/effort-estimate-and-sprint-plan.md>) |
| Risk register | [`docs/project-management/project-risks-and-dependencies.md`](<docs/project-management/project-risks-and-dependencies.md>) |
| Progress metrics | [`docs/project-management/progress-metrics.md`](<docs/project-management/progress-metrics.md>) |
| Supervisor feedback | [`docs/project-management/feedback-record.md`](<docs/project-management/feedback-record.md>) |
| Backlog | YouTrack issues ATC-57 to ATC-70 (link below) |
| AI use | [`docs/ai-use-statement.md`](<docs/ai-use-statement.md>), [`docs/ai-log.md`](<docs/ai-log.md>) |

## PA1 Deliverables

| PA1 report section | Repository evidence |
|---|---|
| Project proposal | [`docs/proposal/project-proposal.md`](docs/proposal/project-proposal.md), [`docs/proposal/project-charter.md`](docs/proposal/project-charter.md) |
| Evidence of relevance | [`docs/requirements/tennis-interviews.md`](docs/requirements/tennis-interviews.md), [`docs/requirements/interview-findings-requirements.md`](docs/requirements/interview-findings-requirements.md) |
| Literature review | [`docs/literature-review/CriticalLiteratureReview.pdf`](docs/literature-review/CriticalLiteratureReview.pdf), [`docs/literature-review/literature-analysis-table.xlsx`](docs/literature-review/literature-analysis-table.xlsx) |
| Existing system comparison | [`docs/comparisons/existing-systems-comparison.md`](docs/comparisons/existing-systems-comparison.md) |
| Technology comparison | [`docs/comparisons/technology-alternatives.md`](docs/comparisons/technology-alternatives.md) |
| Scope and success criteria | [`docs/proposal/project-proposal.md`](docs/proposal/project-proposal.md) section 7 and 12, [`docs/requirements/requirement-priorities-and-acceptance-criteria.md`](docs/requirements/requirement-priorities-and-acceptance-criteria.md) |
| Research question, baseline, metrics | [`docs/proposal/project-proposal.md`](docs/proposal/project-proposal.md) section 13, [`docs/testing/verification-and-evaluation-plan.md`](docs/testing/verification-and-evaluation-plan.md) |
| Task board | YouTrack project (link below) |
| AI use | [`docs/ai-use-statement.md`](docs/ai-use-statement.md), [`docs/ai-log.md`](docs/ai-log.md) |

## Repository Structure

- `src/mobile/` - Flutter application
- `src/backend/` - FastAPI application
- `docs/proposal` - project proposal and scope documentation
- `docs/literature-review/` - scientific literature review
- `docs/comparisons/` - existing systems and technology comparisons
- `docs/requirements/` - functional and non-functional requirements
- `docs/architecture/` - architectural diagrams and editable source files
- `docs/prototype/` - UX/UI prototype materials
- `docs/project-management/` - milestones, risks, and project planning
- `tests/` - shared and integration testing materials
- `config/` - configuration templates

## Project Documentation

All project documentation is maintained in the [`docs/`](docs/) directory.

## Project Management

**YouTrack Project:** [Amateur Tennis Community](https://amateur-tennis-app.youtrack.cloud)

Tasks are tracked in YouTrack and linked to Git branches, commits, and pull requests.

Git branches, commits, and pull requests reference
the corresponding YouTrack issue IDs (ATC-XX).

## Development Workflow

1. Select an assigned YouTrack issue.
2. Create a dedicated feature branch using the issue ID.
3. Implement and test the required changes.
4. Commit changes with the corresponding YouTrack issue ID.
5. Open a pull request referencing the issue.
6. Request code review from another team member.
7. Merge the approved changes into `main`.
8. Update the YouTrack issue status.

## Setup and Testing

The prototype runs one singles tournament from start to finish. It has no sign-in yet: the player is chosen from a list, so do not put it on a public server.

### 1. Backend

It needs **Python 3.12**; the pinned packages may not install on newer versions.

```
git clone https://github.com/Bimbiz/tennis-community-platform.git
cd tennis-community-platform
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` (Windows PowerShell), `source .venv/Scripts/activate` (Git Bash) or `source .venv/bin/activate` (macOS, Linux). Then install the packages and run the tests:

```
pip install -r src/backend/requirements.txt
python -m pytest -v
```

The tests use SQLite in memory. Two concurrency tests need PostgreSQL and are skipped without it; in GitHub Actions they run on every pull request.

Start the server (the data is kept in a local SQLite file):

```
cd src/backend
uvicorn app.main:app --reload
```

In a second terminal, from the root of the repository, load the demo tournament with 8 generated players:

```
python scripts/demo_seed.py
```

The API description is at <http://localhost:8000/docs>. `docker-compose.yml` starts the same backend with PostgreSQL, but this way is not tested yet.

### 2. Mobile app

It needs the Flutter SDK. With the backend running:

```
cd src/mobile
flutter create --project-name tennis_app --org kz.atc --platforms=android,web .
flutter pub get
flutter run
```

`flutter create` is needed only the first time: it adds the platform folders and does not overwrite our files. The app finds the backend by itself on the Android emulator and in the browser; for a real phone see [`src/mobile/README.md`](src/mobile/README.md). Tests: `flutter analyze` and `flutter test`.
