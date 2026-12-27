# AI Prompt Log

Key prompts used during the project, as required by the Capstone rules. The log shows selected prompts and not every message. (Add new entries at the bottom)

Prompts were written in Russian; the log gives English translations of their key part.

| Date | Tool | Who | Prompt (key part) | Used for | Outcome |
|---|---|---|---|---|---|
| 2026-12-14 | Claude | Timur | "Check my diploma project in /dev/ATC against the PA1 brief (attached) and tell me what to do." | Gap analysis against the PA1 requirements | List of missing items: Word report, `pa1` tag, AI use statement and log, explicit success criteria, research question section, README inconsistencies, duplicate files |
| 2026-12-14 | Claude | Timur | "Do it, but don't change anything in the folder yet, make a copy of the folder and work in it." | Drafting PA1 materials in a copy of the repository | Drafts of the project charter, proposal sections 12 and 13, README PA1 section, this log, the AI use statement and the PA1 Word report; reviewed by the team before committing |
| 2026-12-14 | Claude | Timur | "Fix the whole repository copy." | Repository clean-up (ATC-28) | Duplicates removed, document statuses updated |
| 2026-12-15 | Claude | Timur | "Prepare a list of tasks with descriptions in English for YouTrack." | Task board | Descriptions of ATC-27 to ATC-33 |
| 2026-12-18 | Claude | Timur | "Help me update the report for my own part" | Report, AI statement | Individual Contribution section; AI statement aligned with the repository |
| 2026-12-25 | Claude | Timur | [Supervisor's six comments pasted] "Split this into tasks." | Reaction to the supervisor's feedback (ATC-34 to ATC-50) | Task list and descriptions; drafts for ATC-35 to ATC-42 |
| 2026-12-25 | Claude | Timur | "What changed in the PA1 report in ATC-37?" | Correction of the AUC wording | Explanation of the change. Timur then compared the search terms with his browser history, checked the abstracts of the three new sources and added the papers for a second check, which corrected the conclusions about Swiss pairing |
| 2026-12-25 | Claude | Timur | "When you made the diagrams, did you look at the repository?" | Use case and component diagrams (ATC-39) | Comparison with the repository; a missing link and a wrong relation were found and corrected |
| 2026-12-26 | Claude | Timur | "Check branch 44." | Review of pull request 43 | Three problems found (indentation, location of `pytest.ini`, cache files); Timur confirmed them by running the branch; corrected by Arlan |
| 2026-12-26 | Claude | Timur | "I am going to work in Figma now, will you help?"; "Could you fix the transitions in the prototype and adjust the places I forgot to change?" | Prototype (ATC-43) | New screens and links added in the team's Figma file; Home was changed by Timur; exports checked and committed by Timur |
| 2026-12-26 | Claude | Timur | "0004 stays Proposed, we may change it later; 0005 Proposed; 0006 Accepted." | Decision records (ATC-45) | Statuses decided by the team; wording of the records adjusted |
| 2026-12-26 | Claude | Timur | "Let's do 48." | Backlog (ATC-48) | Texts of 14 issues; created in YouTrack by Timur |
| 2026-12-26 | Claude | Timur | "Go ahead." (after a proposal to draft the PA2 report) | PA2 report (ATC-50) | Draft of the report, README update, this log and the AI use statement; to be checked by Timur before submission |
| 2026-12-25 to 27 | Claude | Timur | Request to draft the Flutter screens of the core scenario (several prompts, shortened) | Mobile app (ATC-53) | Draft of the screens, API client and tests; run and tested by Timur in Chrome and on the Android emulator |
| 2026-12-25 to 27 | Claude | Timur | Request to draft the backend of the core scenario (several prompts, shortened) | Backend (ATC-52) | Draft of the API, Swiss pairing and tests, tested and committed by Timur by agreement with Arlan |
| 2026-12-27 | Claude | Timur | "By the way, the code has no check for an impossible score." | Score validation | Rules added to the backend draft with tests; the gap was found by Timur during manual testing |
| 2026-12-27 | Claude | Timur | YouTrack export attached, request for the metrics and the report (shortened) | Metrics and MTR report (ATC-54, ATC-55) | Script, chart, draft of the metrics, risk update and report |

We could not reconstruct the prompts used earlier in the project (September to November 2026), as they were not recorded at the time. From December 2026 we record key prompts in this log. If we find earlier prompts related to this project, we will add them here. How AI tools were used in that period is described in [`ai-use-statement.md`](ai-use-statement.md).
