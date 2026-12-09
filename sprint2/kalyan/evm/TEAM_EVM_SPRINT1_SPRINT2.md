# Team Earned Value Management – All Sprint 1 and Sprint 2 User Requirements

**Module:** CO7095 Software Measurement and QA
**Prepared by:** Kalyan
**Related issue:** S2-16 Prepare Earned Value Management (EVM)
**Reporting date:** 9 December 2026 (Sprint 2 runs 24 November – 14 December 2026)

## 1. Purpose

This document applies Earned Value Management to **all 27 user requirements** planned for Sprint 1 and Sprint 2, across all four team members. My individual EVM is in `EARNED_VALUE_MANAGEMENT.md` in this folder.

## 2. Method

- **Value unit:** story points from `USER_REQUIREMENTS.md`.
- **Points basis:** the team's agreed per-story Planning Poker points are not recorded in the repository (only the per-member three-sprint totals are: Chethan 26, Shashank 24, Vaishnavi 26, Kalyan 33). The suggested points in `USER_REQUIREMENTS.md` are therefore used for every story. For Kalyan the suggested points equal the agreed total (33). For the other members the suggested totals are slightly higher (29, 28 and 28), so PV and EV may change by a few points once agreed per-story values are recorded; SPI is affected much less because PV and EV move together.
- **Allocation:** `docs/cmmi_level_2/01_requirements_management/requirements_management.md`.
- **Whole-project budget (all 40 stories, 3 sprints):** 109 points (`docs/cmmi_level_2/03_project_planning/planning_evidence.md`).
- **Planned Value (PV):** points of the stories planned to be finished by each reporting point.
- **Earned Value (EV):** points of the stories with **implementation and passing-test evidence submitted to the repository** (merged to `main` or in an open pull request). Every test suite listed below was re-run on 9 December 2026.
- **SV = EV − PV**, **SPI = EV / PV**.

## 3. Story-Level Status

### 3.1 Sprint 1 (planned: 34 points)

| Story | Title | Owner | Points | Evidence | Earned |
|---|---|---|---:|---|---:|
| UR01 | Register an account | Chethan | 3 | `sprint1/chethan/` – merged (PR #42); tests pass | 3 |
| UR04 | View my profile | Chethan | 2 | `sprint1/chethan/` – merged (PR #42); tests pass | 2 |
| UR05 | Update my profile name | Chethan | 2 | `sprint1/chethan/` – merged (PR #42); tests pass | 2 |
| UR02 | Sign in | Shashank | 3 | `sprint1/shashank/` – open PR #41; 13 tests pass | 3 |
| UR08 | View a project | Shashank | 2 | `sprint1/shashank/` – open PR #41; tests pass | 2 |
| UR11 | Add a project member | Shashank | 3 | `sprint1/shashank/` – open PR #41; tests pass | 3 |
| UR03 | Sign out | Vaishnavi | 2 | No individual evidence in the repository | 0 |
| UR07 | Create a project | Vaishnavi | 3 | No individual evidence in the repository | 0 |
| UR12 | List project members | Vaishnavi | 2 | No individual evidence in the repository | 0 |
| UR14 | Submit a bug report | Kalyan | 3 | `sprint1/kalyan/` – merged (PR #44); tests pass | 3 |
| UR18 | Set bug severity | Kalyan | 2 | `sprint1/kalyan/` – merged (PR #44); tests pass | 2 |
| UR20 | View project bugs | Kalyan | 2 | `sprint1/kalyan/` – merged (PR #44); tests pass | 2 |
| UR21 | View a bug report | Kalyan | 2 | `sprint1/kalyan/` – merged (PR #44); tests pass | 2 |
| UR22 | Edit a bug report | Kalyan | 3 | `sprint1/kalyan/` – merged (PR #44); tests pass | 3 |
| | **Sprint 1 total** | | **34** | | **27** |

### 3.2 Sprint 2 (planned: 36 points)

| Story | Title | Owner | Points | Evidence | Earned |
|---|---|---|---:|---|---:|
| UR06 | Protect account passwords | Chethan | 5 | `sprint2/chethan/` – merged (PR #43); tests pass | 5 |
| UR09 | List my projects | Chethan | 2 | `sprint2/chethan/` – merged (PR #43); tests pass | 2 |
| UR10 | Update a project | Chethan | 3 | `sprint2/chethan/` – merged (PR #43); tests pass | 3 |
| UR15 | Include reproduction steps | Shashank | 2 | `sprint2/shashank/` – open PR #41; 11 tests pass | 2 |
| UR16 | Include expected and actual results | Shashank | 2 | `sprint2/shashank/` – open PR #41; tests pass | 2 |
| UR19 | Set bug priority | Shashank | 2 | `sprint2/shashank/` – open PR #41; tests pass | 2 |
| UR17 | Include the environment | Vaishnavi | 2 | `sprint2/vaishnavi/implementation/UR17_Implementation.py` – runnable check passes | 2 |
| UR33 | Filter bugs by severity and priority | Vaishnavi | 3 | `sprint2/vaishnavi/` documentation citing shared `test_main.py` filter tests (pass) | 3 |
| UR35 | Export bugs to CSV | Vaishnavi | 3 | `sprint2/vaishnavi/` documentation citing shared `test_main.py` CSV tests (pass) | 3 |
| UR23 | Prevent duplicate open bug reports | Kalyan | 3 | `sprint2/kalyan/` – merged (PR #44); tests pass | 3 |
| UR24 | Change a bug's status | Kalyan | 3 | `sprint2/kalyan/` – merged (PR #44); tests pass | 3 |
| UR25 | Record status history | Kalyan | 3 | `sprint2/kalyan/` – merged (PR #44); tests pass | 3 |
| UR26 | Assign a bug to a project member | Kalyan | 3 | `sprint2/kalyan/` – merged (PR #44); tests pass | 3 |
| | **Sprint 2 total** | | **36** | | **36** |

## 4. Test Execution Used for EV (re-run 9 December 2026)

| Member | Command | Result |
|---|---|---|
| Chethan | `python -m unittest sprint1.chethan.tests.test_sprint1 sprint2.chethan.tests.test_sprint2` | 28 tests, OK |
| Shashank | `python -m unittest discover -s sprint1/shashank/tests -t .` and the same for `sprint2/shashank/tests` (branch `shashank-sprint1-sprint2`) | 13 + 11 tests, OK |
| Vaishnavi | `python sprint2/vaishnavi/implementation/UR17_Implementation.py` | "UR17 demonstration: PASS" |
| Kalyan | `python -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2` | 53 tests, OK |
| Shared app | `python -m unittest test_main` | 49 tests, OK |

## 5. Team EVM Results

### 5.1 Cumulative (schedule performance)

| Reporting point | PV | EV | SV = EV − PV | SPI = EV / PV |
|---|---:|---:|---:|---:|
| End of Sprint 1 | 34 | 27 | −7 | 0.79 |
| 9 December 2026 (Sprint 2) | 70 | 63 | −7 | 0.90 |

### 5.2 By sprint

| Sprint | PV | EV | SV | SPI |
|---|---:|---:|---:|---:|
| Sprint 1 | 34 | 27 | −7 | 0.79 |
| Sprint 2 | 36 | 36 | 0 | 1.00 |

### 5.3 By team member (Sprint 1 + Sprint 2)

| Member | PV | EV | SV | SPI | Note |
|---|---:|---:|---:|---:|---|
| Chethan | 17 | 17 | 0 | 1.00 | Merged (PR #42, #43) |
| Shashank | 14 | 14 | 0 | 1.00 | Evidence in open PR #41, not yet merged |
| Vaishnavi | 15 | 8 | −7 | 0.53 | Sprint 1 evidence (UR03, UR07, UR12) missing |
| Kalyan | 24 | 24 | 0 | 1.00 | Merged (PR #44, #45) |
| **Team** | **70** | **63** | **−7** | **0.90** | |

### 5.4 Whole-project progress

| Measure | Value |
|---|---:|
| Budget at Completion (BAC), all 40 stories | 109 points |
| Planned complete by end of Sprint 2 | 70 / 109 = 64.2% |
| Earned so far | 63 / 109 = 57.8% |
| Remaining work (BAC − EV) | 46 points |

## 6. Cost Performance

Cost performance needs actual hours (AC) from each member. Only my own figure is available:

| Member | EV (points) | EV (hours at 3 h/point) | AC (hours) | CV | CPI |
|---|---:|---:|---:|---:|---:|
| Kalyan | 24 | 72 | 66 (my own estimate; no timesheet kept) | +6 | 1.09 |
| Chethan | 17 | 51 | [to be provided by Chethan] | – | – |
| Shashank | 14 | 42 | [to be provided by Shashank] | – | – |
| Vaishnavi | 8 | 24 | [to be provided by Vaishnavi] | – | – |

Team CPI can be calculated once each member records their actual hours.

## 7. Interpretation

1. **Sprint 2 was delivered exactly to plan (SPI = 1.00).** All 13 Sprint 2 stories have evidence.
2. **The team is 7 points behind overall (SPI = 0.90).** The whole gap comes from Sprint 1: UR03, UR07 and UR12 have no individual evidence in the repository.
3. **The schedule risk is low.** The shared Flask application already implements sign-out, project creation and member listing, and the shared suite tests them (`test_user_can_log_out`, `test_project_creation_requires_login`, `test_creator_can_add_and_list_project_member`). Once Vaishnavi submits evidence for these three stories, EV rises to 70 and SPI to 1.00.
4. **Shashank's 14 points are earned but not yet merged.** If only merged work were counted, EV would be 49 and SPI 0.70. Merging PR #41 removes this risk.

## 8. Actions to Reach SPI = 1.00

| # | Action | Owner | Effect |
|---|---|---|---|
| 1 | Submit Sprint 1 evidence for UR03, UR07, UR12 | Vaishnavi | +7 EV; SPI → 1.00 |
| 2 | Review and merge PR #41 | Shashank / Chethan | Earned value becomes merged evidence |
| 3 | Record actual hours for Sprint 1 and Sprint 2 | Each member | Enables team CV and CPI |
