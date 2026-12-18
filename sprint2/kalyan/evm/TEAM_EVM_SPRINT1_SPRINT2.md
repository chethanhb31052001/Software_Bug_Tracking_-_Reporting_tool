# Team Earned Value Management – All Sprint 1 and Sprint 2 User Requirements

**Module:** CO7095 Software Measurement and QA
**Prepared by:** Kalyan
**Related issue:** S2-16 Prepare Earned Value Management (EVM) (#34)
**Reporting date:** 12 December 2026 (Sprint 2 runs 24 November – 14 December 2026)

## 1. Purpose

This document applies Earned Value Management to **all 27 user requirements** planned for Sprint 1 and Sprint 2, across all four team members. It combines the four individual EVM reports:

| Member | Individual EVM report | Stories |
|---|---|---|
| Chethan | *Individual EVM: Software Bug Tracking and Reporting* | UR01, UR04, UR05, UR06, UR09, UR10 |
| Shashank | *Individual EVM – Sprint 1 and Sprint 2* | UR02, UR08, UR11, UR15, UR16, UR19 |
| Vaishnavi | *Individual Earned Value Management* | UR03, UR07, UR12, UR17, UR33, UR35 |
| Kalyan | `EARNED_VALUE_MANAGEMENT.md` (this folder) | UR14, UR18, UR20–UR26 |

## 2. Method

- **Story points:** each member's own reported points. This gives **69 points** for Sprint 1 and 2. The previous version used the suggested points in `USER_REQUIREMENTS.md` (70); the one-point difference is UR06, which Chethan records as 4 points and `USER_REQUIREMENTS.md` suggests as 5.
- **Budget rate:** **3 person-hours per story point**, the rate used by three of the four members. Chethan's report uses 2.5 hours per point and states that the rate "should match the rate agreed for the whole team"; his budget is therefore normalised to 3 hours per point here. Section 5.3 shows the result with his own rate.
- **Planned Value (PV):** budgeted hours of the stories planned to be complete by the reporting point.
- **Earned Value (EV):** budgeted hours of the stories with **implementation and passing-test evidence merged to `main`**. All suites were re-run on 12 December 2026 (see `../team_testing/TEAM_TEST_EVIDENCE.md`).
- **Actual Cost (AC):** each member's estimated actual hours from their individual report. **No member kept a timesheet**; all four AC figures are retrospective estimates.
- **Formulas:** SV = EV − PV; CV = EV − AC; SPI = EV / PV; CPI = EV / AC. Team CPI is calculated from total EV and total AC, not by averaging members' CPIs.

## 3. Story-Level Status (12 December 2026)

### 3.1 Sprint 1 – 34 points, 102 planned hours

| Story | Title | Owner | Points | Evidence on `main` | Earned |
|---|---|---|---:|---|---:|
| UR01 | Register an account | Chethan | 3 | `sprint1/chethan/` (PR #42); 15 tests pass | 3 |
| UR04 | View my profile | Chethan | 2 | `sprint1/chethan/` (PR #42) | 2 |
| UR05 | Update my profile name | Chethan | 2 | `sprint1/chethan/` (PR #42) | 2 |
| UR02 | Sign in | Shashank | 3 | `sprint1/shashank/` (PR #41, merged 9 Dec); 13 tests pass | 3 |
| UR08 | View a project | Shashank | 2 | `sprint1/shashank/` (PR #41) | 2 |
| UR11 | Add a project member | Shashank | 3 | `sprint1/shashank/` (PR #41) | 3 |
| UR03 | Sign out | Vaishnavi | 2 | `sprint1/vaishnavi/` (PR #48, merged 11 Dec); 19 tests pass | 2 |
| UR07 | Create a project | Vaishnavi | 3 | `sprint1/vaishnavi/` (PR #48) | 3 |
| UR12 | List project members | Vaishnavi | 2 | `sprint1/vaishnavi/` (PR #48) | 2 |
| UR14 | Submit a bug report | Kalyan | 3 | `sprint1/kalyan/` (PR #44); 30 tests pass | 3 |
| UR18 | Set bug severity | Kalyan | 2 | `sprint1/kalyan/` (PR #44) | 2 |
| UR20 | View project bugs | Kalyan | 2 | `sprint1/kalyan/` (PR #44) | 2 |
| UR21 | View a bug report | Kalyan | 2 | `sprint1/kalyan/` (PR #44) | 2 |
| UR22 | Edit a bug report | Kalyan | 3 | `sprint1/kalyan/` (PR #44) | 3 |
| | **Sprint 1 total** | | **34** | | **34** |

### 3.2 Sprint 2 – 35 points, 105 planned hours

| Story | Title | Owner | Points | Evidence on `main` | Earned |
|---|---|---|---:|---|---:|
| UR06 | Protect account passwords | Chethan | 4 | `sprint2/chethan/` (PR #43); 13 tests pass | 4 |
| UR09 | List my projects | Chethan | 2 | `sprint2/chethan/` (PR #43) | 2 |
| UR10 | Update a project | Chethan | 3 | `sprint2/chethan/` (PR #43) | 3 |
| UR15 | Include reproduction steps | Shashank | 2 | `sprint2/shashank/` (PR #41); 11 tests pass | 2 |
| UR16 | Include expected and actual results | Shashank | 2 | `sprint2/shashank/` (PR #41) | 2 |
| UR19 | Set bug priority | Shashank | 2 | `sprint2/shashank/` (PR #41) | 2 |
| UR17 | Include the environment | Vaishnavi | 2 | `sprint2/vaishnavi/` (PR #47, merged 11 Dec); 21 tests pass | 2 |
| UR33 | Filter bugs by severity and priority | Vaishnavi | 3 | `sprint2/vaishnavi/` (PR #47) | 3 |
| UR35 | Export bugs to CSV | Vaishnavi | 3 | `sprint2/vaishnavi/` (PR #47) | 3 |
| UR23 | Prevent duplicate open bug reports | Kalyan | 3 | `sprint2/kalyan/` (PR #44); 23 tests pass | 3 |
| UR24 | Change a bug's status | Kalyan | 3 | `sprint2/kalyan/` (PR #44) | 3 |
| UR25 | Record status history | Kalyan | 3 | `sprint2/kalyan/` (PR #44) | 3 |
| UR26 | Assign a bug to a project member | Kalyan | 3 | `sprint2/kalyan/` (PR #44) | 3 |
| | **Sprint 2 total** | | **35** | | **35** |

In addition, the team acceptance suite (`../team_testing/test_team_acceptance.py`) tests the acceptance criteria of all 27 stories against the shared application: 60 tests, all passing.

## 4. Schedule Performance

### 4.1 Cumulative, at the reporting date

| Reporting point | PV (h) | EV (h) | SV (h) | SPI |
|---|---:|---:|---:|---:|
| **12 December 2026** | **207** | **207** | **0** | **1.00** |

### 4.2 By sprint

| Sprint | Points | PV (h) | EV (h) | SV (h) | SPI |
|---|---:|---:|---:|---:|---:|
| Sprint 1 | 34 | 102 | 102 | 0 | 1.00 |
| Sprint 2 | 35 | 105 | 105 | 0 | 1.00 |
| **Total** | **69** | **207** | **207** | **0** | **1.00** |

**Timing caveat:** all Sprint 1 evidence was committed during Sprint 2, between 4 and 11 December 2026 (repository history). Measured strictly by repository evidence at the end of Sprint 1 (23 November), EV would have been 0. The Sprint 1 figures above, like the four individual reports, treat Sprint 1 work as completed within its sprint and evidenced later.

## 5. Cost Performance

### 5.1 By team member (Sprint 1 + Sprint 2, 3 h per point)

| Member | Points | PV = EV (h) | AC (h, estimated) | CV (h) | CPI |
|---|---:|---:|---:|---:|---:|
| Chethan | 16 | 48 | 42 | +6 | 1.14 |
| Shashank | 14 | 42 | 48 | −6 | 0.88 |
| Vaishnavi | 15 | 45 | 52 | −7 | 0.87 |
| Kalyan | 24 | 72 | 66 | +6 | 1.09 |
| **Team** | **69** | **207** | **208** | **−1** | **0.995 (≈ 1.00)** |

### 5.2 By sprint

| Sprint | EV (h) | AC (h): Chethan + Shashank + Vaishnavi + Kalyan | CV (h) | CPI |
|---|---:|---:|---:|---:|
| Sprint 1 | 102 | 105 (20 + 27 + 24 + 34) | −3 | 0.97 |
| Sprint 2 | 105 | 103 (22 + 21 + 28 + 32) | +2 | 1.02 |
| **Total** | **207** | **208** | **−1** | **1.00** |

### 5.3 Sensitivity: Chethan's own rate (2.5 h per point)

| Basis | Team PV = EV (h) | Team AC (h) | CV (h) | CPI |
|---|---:|---:|---:|---:|
| Common rate, 3 h per point (used above) | 207 | 208 | −1 | 1.00 |
| Each member's own rate | 199 | 208 | −9 | 0.96 |

With Chethan's own rate, his CPI falls from 1.14 to 0.95 (40 / 42) and the team CPI from 1.00 to 0.96. Either way, team cost performance is within about 4% of plan.

## 6. Whole-Project Progress

| Measure | Value |
|---|---:|
| Budget at Completion (BAC), all 40 stories (`docs/cmmi_level_2/03_project_planning/planning_evidence.md`) | 109 points |
| Planned and earned by the end of Sprint 2 | 69 / 109 = 63.3% |
| Remaining for Sprint 3 (BAC − EV) | 40 points (36.7%) |

## 7. Interpretation

1. **Schedule: on plan (SPI = 1.00).** All 27 Sprint 1 and Sprint 2 stories now have merged implementation and passing-test evidence.
2. **Cost: on budget (team CPI ≈ 1.00, CV = −1 hour).** Two members finished under their allowance (Chethan, Kalyan) and two over it (Shashank, Vaishnavi); the differences almost cancel out.
3. **Sprint 1 cost slightly more than planned** (CPI 0.97), which is consistent with set-up and learning effort early in the project; Sprint 2 was slightly under budget (CPI 1.02).
4. **The cost figures are weak evidence.** All AC values are retrospective estimates made without timesheets, and Chethan used a different budget rate. CPI should be treated as indicative only.

## 8. Actions

| # | Action | Owner | Effect |
|---|---|---|---|
| 1 | Confirm one team budget rate (3 h per point proposed) | Team; Chethan to update his report | Removes the 2.5 vs 3 h difference (Section 5.3) |
| 2 | Agree the points for UR06 (4 or 5) | Team | Fixes PV and BAC consistently |
| 3 | Keep a simple daily timesheet in Sprint 3 | Each member | Gives real AC, so CPI becomes measured rather than estimated |
| 4 | Commit evidence within the sprint it belongs to | Each member | Lets end-of-sprint EVM be measured from the repository (Section 4.2 caveat) |

## 9. Data Sources

- Story points and estimated hours: the four individual EVM reports listed in Section 1
- Completion: merged pull requests #41–#45 and #47–#49, and the 12 December 2026 test re-run (`../team_testing/TEAM_TEST_RUN.txt`)
- Whole-project budget: `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
