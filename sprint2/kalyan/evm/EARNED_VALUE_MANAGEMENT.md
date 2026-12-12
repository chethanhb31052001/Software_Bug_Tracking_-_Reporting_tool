# Earned Value Management (EVM) – Kalyan's Sprint 1 and Sprint 2 Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Related issue:** S2-16 Prepare Earned Value Management (EVM)
**Reporting date:** 12 December 2026

## 1. Purpose

This document compares the work I planned with the work I completed for my Sprint 1 and Sprint 2 user stories, using Earned Value Management.

## 2. Value Unit and Budget

- **Value unit:** story points from `USER_REQUIREMENTS.md`. They match my Planning Poker votes, and my three-sprint total of 33 points matches `docs/cmmi_level_2/03_project_planning/planning_evidence.md`.
- A story is **earned** only when it is implemented **and** all its individual tests pass.

| Sprint | Story | Points |
|---|---|---:|
| Sprint 1 | UR14 – Submit a bug report | 3 |
| Sprint 1 | UR18 – Set bug severity | 2 |
| Sprint 1 | UR20 – View project bugs | 2 |
| Sprint 1 | UR21 – View a bug report | 2 |
| Sprint 1 | UR22 – Edit a bug report | 3 |
| Sprint 2 | UR23 – Prevent duplicate open bug reports | 3 |
| Sprint 2 | UR24 – Change a bug's status | 3 |
| Sprint 2 | UR25 – Record status history | 3 |
| Sprint 2 | UR26 – Assign a bug to a project member | 3 |
| | **Budget at Completion (BAC) for Sprint 1 and 2** | **24** |

## 3. Formulas

- PV (Planned Value) = points planned to be complete by the reporting point
- EV (Earned Value) = points actually complete (implemented and tested) by the reporting point
- SV = EV − PV
- SPI = EV / PV
- CV = EV(hours) − AC
- CPI = EV(hours) / AC, where EV(hours) = EV points × planned hours per point

## 4. Schedule Performance

| Reporting point | PV (cumulative points) | EV (cumulative points) | SV | SPI |
|---|---:|---:|---:|---:|
| End of Sprint 1 | 12 | 12 | 0 | 1.00 |
| Sprint 2 reporting date (9 December 2026) | 24 | 24 | 0 | 1.00 |

**Evidence of completion:** all 30 Sprint 1 tests (`sprint1/kalyan/results/SPRINT1_PYTHON_TEST_RUN.txt`) and all 23 Sprint 2 tests (`sprint2/kalyan/results/SPRINT2_PYTHON_TEST_RUN.txt`) pass.

## 5. Cost Performance

**Planned rate:** 3 hours per story point, so the planned budget is 24 × 3 = **72 hours**.

**Actual cost (AC):** no timesheet was kept during the sprints, so the hours below are my own estimate, reconstructed on 9 December 2026 from the work recorded in the repository.

| Activity | Evidence | Estimated hours |
|---|---|---:|
| Reading the requirements and planning my stories (Sprint 1 and 2) | Issues S1-03, S1-05, S1-06, S1-11; nine assigned stories | 10 |
| Implementing UR14–UR26 | 6 Python modules, 139 statements | 18 |
| Testing and fixing | 53 tests, defect DEF-01, coverage raised from 95% to 100% | 16 |
| Documentation and evidence | User stories, test cases, results, COCOMO II, EVM, coverage and review files | 14 |
| Team meetings and GitHub work | Sprint planning, issues and pull request | 8 |
| **Total (AC)** | | **66** |

### Actual hours by user story

The same 66 hours, split by user story and sprint (estimated; no timesheet was kept):

| Sprint | Story | Points | Planned hours (PV = EV) | Estimated actual hours (AC) | CV | CPI |
|---|---|---:|---:|---:|---:|---:|
| 1 | UR14 – Submit a bug report | 3 | 9 | 9 | 0 | 1.00 |
| 1 | UR18 – Set bug severity | 2 | 6 | 5 | +1 | 1.20 |
| 1 | UR20 – View project bugs | 2 | 6 | 6 | 0 | 1.00 |
| 1 | UR21 – View a bug report | 2 | 6 | 5 | +1 | 1.20 |
| 1 | UR22 – Edit a bug report | 3 | 9 | 9 | 0 | 1.00 |
| | **Sprint 1 total** | **12** | **36** | **34** | **+2** | **1.06** |
| 2 | UR23 – Prevent duplicate open bug reports | 3 | 9 | 9 | 0 | 1.00 |
| 2 | UR24 – Change a bug's status | 3 | 9 | 8 | +1 | 1.13 |
| 2 | UR25 – Record status history | 3 | 9 | 6 | +3 | 1.50 |
| 2 | UR26 – Assign a bug to a project member | 3 | 9 | 9 | 0 | 1.00 |
| | **Sprint 2 total** | **12** | **36** | **32** | **+4** | **1.13** |
| | **Overall** | **24** | **72** | **66** | **+6** | **1.09** |

| Measure | Calculation | Value |
|---|---|---:|
| Planned hours per story point | — | 3 |
| EV in hours | 24 points × 3 | 72 |
| AC | Estimated actual hours | 66 |
| CV = EV(hours) − AC | 72 − 66 | **+6 hours** |
| CPI = EV(hours) / AC | 72 / 66 | **1.09** |

## 6. Interpretation

- **SPI = 1.00** at both reporting points: all planned stories were completed on schedule, with no schedule variance.
- **CPI = 1.09** and **CV = +6 hours:** the stories were completed in about 6 fewer hours than planned, so the work was slightly under budget. (Above 1.00 means fewer hours than planned; below 1.00 means more.)

## 7. Data Sources

- Story points: `USER_REQUIREMENTS.md` and `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- Completion: individual test outputs in `sprint1/kalyan/results/` and `sprint2/kalyan/results/`
- Actual hours: my own estimate, reconstructed on 9 December 2026 (no timesheet was kept)
